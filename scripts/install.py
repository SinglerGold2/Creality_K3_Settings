#!/usr/bin/env python3
"""Install the Creality K3 configuration from GitHub.

Runs on the printer with the Klippy Python 3 environment. It downloads the
repository tarball, replaces the six config files, saves a copy of the new
files and restarts Klipper.

The current configuration is not backed up. Keep your own copy if you changed
it. The vendor original is captured once per firmware version, right after the
firmware update.

Use --dry-run (or K3_DRY_RUN=1) to download and inspect without writing.
"""
import io
import json
import os
import subprocess
import sys
import tarfile
import time
import urllib.request

REPO = 'SinglerGold2/Creality_K3_Settings'
BRANCH = 'main'
URL = f'https://github.com/{REPO}/archive/refs/heads/{BRANCH}.tar.gz'
CONFIG = '/mnt/UDISK/printer_data/config'
API = 'http://127.0.0.1:7125'
FILES = [
    'printer.cfg',
    'gcode_macro.cfg',
    'box.cfg',
    'sensorless.cfg',
    'printer_params.cfg',
    'motor_control.cfg',
]
DRY = '--dry-run' in sys.argv or os.environ.get('K3_DRY_RUN') == '1'


def say(text):
    print(text, flush=True)


def download():
    with urllib.request.urlopen(URL, timeout=60) as response:
        return response.read()


def extract(data):
    archive = tarfile.open(fileobj=io.BytesIO(data), mode='r:gz')
    root = archive.getmembers()[0].name.split('/')[0]
    found = {}
    for member in archive.getmembers():
        parts = member.name.split('/')
        if (len(parts) == 3 and parts[0] == root and parts[1] == 'config'
                and parts[2] in FILES and member.isfile()):
            found[parts[2]] = archive.extractfile(member).read()
    missing = [name for name in FILES if name not in found]
    if missing:
        raise SystemExit('missing files in archive: ' + ', '.join(missing))
    return found


def save_installed(files):
    stamp = time.strftime('%Y%m%d-%H%M%S')
    path = f'/mnt/SDCARD/k3-config-installed-{stamp}.tgz'
    if os.path.exists(path):
        raise SystemExit('refusing to overwrite ' + path)
    with tarfile.open(path, 'w:gz') as archive:
        for name in FILES:
            data = files[name]
            info = tarfile.TarInfo('config/' + name)
            info.size = len(data)
            info.mtime = int(time.time())
            archive.addfile(info, io.BytesIO(data))
    return path


def wait_ready(timeout=90):
    end = time.time() + timeout
    while time.time() < end:
        try:
            with urllib.request.urlopen(API + '/printer/info', timeout=5) as response:
                if json.load(response)['result']['state'] == 'ready':
                    return True
        except Exception:
            pass
        time.sleep(2)
    return False


def restart():
    subprocess.call(['/etc/init.d/klipper', 'restart'])


def main():
    say('Creality K3 configuration installer')
    say('This replaces the six files in ' + CONFIG + '.')
    say('Your current configuration is not backed up. Keep your own copy if you changed it.')
    if not os.path.isdir(CONFIG):
        raise SystemExit('config path not found: ' + CONFIG)
    if DRY:
        say('dry run: nothing is written')
    else:
        if input('Type yes to continue: ').strip().lower() != 'yes':
            raise SystemExit('aborted')

    files = extract(download())
    say('downloaded ' + str(len(files)) + ' files')

    if DRY:
        for name in FILES:
            say('  ' + name + ': ' + str(len(files[name])) + ' bytes')
        return

    for name in FILES:
        with open(os.path.join(CONFIG, name), 'wb') as handle:
            handle.write(files[name])
    saved = save_installed(files)
    say('new files saved: ' + saved)
    say('restarting Klipper')
    restart()

    if not wait_ready():
        say('Klipper did not become ready.')
        say('Restore your own backup or the firmware original, then run:')
        say('  /etc/init.d/klipper restart')
        raise SystemExit(1)

    say('Klipper is ready')
    try:
        with urllib.request.urlopen(API + '/printer/objects/query?box', timeout=5) as response:
            box = json.load(response)['result']['status']['box']
        say('CFS box: ' + str(box.get('state')))
    except Exception as error:
        say('box check failed: ' + str(error))


main()
