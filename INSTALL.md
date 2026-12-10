# Installation

This guide installs the configuration on a Creality K3 over SSH. The printer must be reachable in your network.

## Requirements

- Creality K3 (F039) with CFS-Nano and the four-nozzle tool changer
- SSH access as `root`; enable root access on the touchscreen first, see step 0
- Klipper, Moonraker and Fluidd running
- A terminal on your computer

Replace `PRINTER` in the commands with the printer address, for example `192.168.1.50`.

## 0. Enable root access on the printer

The installation uses SSH as `root`. On the K3, root access has to be enabled on the touchscreen first.

1. Open **System** and select **Root account**.
2. Turn on **Root access**.
3. Read the **Root Disclaimer**, tick the confirmation and accept.
4. Wait about 30 seconds. A dialog shows **Account: root** and the password.
5. The Root account page then shows the account, password, Fluid URL and Camera URL. Use these credentials for SSH.

The password may be unique to your printer. Use the one shown on your display. The screenshots show an example printer; your address and password may differ.

![System menu with Root account](docs/images/root-1-system.jpg)
![Root access toggle](docs/images/root-2-toggle.jpg)
![Root disclaimer](docs/images/root-3-disclaimer.jpg)
![Password dialog](docs/images/root-4-password.jpg)
![Root account page with credentials](docs/images/root-5-credentials.jpg)

## Quick install (one command)

The printer has Python but no `wget`, `curl` or `tar`. The installer uses the Klippy Python environment and needs internet access to GitHub.

1. Log in: `ssh root@<printer-ip>`.
2. Run:

```bash
/usr/share/klippy-env/bin/python -c "import urllib.request;exec(urllib.request.urlopen('https://raw.githubusercontent.com/SinglerGold2/Creality_K3_Settings/main/scripts/install.py').read())"
```

3. Type `yes` when asked.

The installer replaces the six files in `/mnt/UDISK/printer_data/config`, restarts Klipper with `/etc/init.d/klipper restart` and waits for `ready`. **Back up your current configuration first.** If something goes wrong, copy the old files back and restart Klipper. Review `scripts/install.py` in the repository before running it.

## Manual install

## 1. Back up the current configuration

Back up the current configuration before installing. If something goes wrong, copy the files back and restart Klipper. The archive contains the complete `config` folder:

```bash
PRINTER=192.168.1.50
ssh root@$PRINTER 'tar czf - -C /mnt/UDISK/printer_data config' > k3-config-backup-$(date +%F-%H%M).tgz
ls -l k3-config-backup-*.tgz
```

Keep the archive until the printer has completed a test print.

## 2. Download the files

```bash
git clone https://github.com/SinglerGold2/Creality_K3_Settings.git
cd Creality_K3_Settings
```

Without Git, use **Code > Download ZIP** on the repository page and unpack it.

## 3. Copy the configuration

The K3 stores its configuration in `/mnt/UDISK/printer_data/config`. Copy all six files.

**This replaces the existing `printer.cfg`, `gcode_macro.cfg`, `box.cfg`, `sensorless.cfg`, `printer_params.cfg` and `motor_control.cfg`. There is no merge and no automatic backup.**

```bash
for f in config/*.cfg; do
  cat "$f" | ssh root@$PRINTER "cat > /mnt/UDISK/printer_data/config/$(basename "$f")"
done
```

`scp` may fail on the K3 because the SSH server does not provide an SFTP subsystem. The `cat | ssh` form above works without SFTP.

## 4. Restart Klipper

```bash
ssh root@$PRINTER '/etc/init.d/klipper restart'
```

Do **not** use `FIRMWARE_RESTART` on this firmware. It can fail with:

```text
Can not update MCU rpi config as it is shutdown
```

The service restart starts the host MCU cleanly.

## 5. Verify

Wait about 30 seconds, then check Klipper:

```bash
curl -s http://$PRINTER:7125/printer/info
```

Expected: `"state": "ready"`. Check the CFS box:

```bash
curl -s "http://$PRINTER:7125/printer/objects/query?box"
```

Expected: `"state": "connect"` and `"is_online": true`.

In Fluidd the macro list should show the new groups after a page reload.

## 6. Revert

Restore the backup from step 1 and restart:

```bash
ssh root@$PRINTER 'cd /mnt/UDISK/printer_data && tar xzf - config' < k3-config-backup-YYYY-MM-DD-HHMM.tgz
ssh root@$PRINTER '/etc/init.d/klipper restart'
```

## Windows: copy with WinSCP

WinSCP works with the **SCP** protocol. SFTP is not available on the K3, so do not use the default SFTP setting.

1. Download the repository ZIP and unpack it.
2. Enable root access on the display (step 0).
3. In WinSCP create a site:
   - File protocol: **SCP**
   - Host name: printer IP
   - Port number: 22
   - User name: `root`
   - Password: the one shown on the display
4. Connect and accept the host key after checking it.
5. Left panel: open the `config` folder from the unpacked repository. Right panel: open `/mnt/UDISK/printer_data/config`.
6. Back up: select the six existing `.cfg` files and download them to the PC.
7. Upload the six `.cfg` files from the repository `config/` folder into `/mnt/UDISK/printer_data/config` and confirm overwriting.
8. Restart Klipper: open a terminal in WinSCP (**Commands > Open Terminal**) or use PowerShell, and run:

```bash
/etc/init.d/klipper restart
```

9. Verify in Fluidd that Klipper is `ready` and the CFS box is `connect`.

If the SCP protocol fails, use the one-command installer over SSH or Windows OpenSSH. In PowerShell:

```powershell
type config\printer.cfg | ssh root@<printer-ip> "cat > /mnt/UDISK/printer_data/config/printer.cfg"
```

## macOS and Linux: copy over SSH

The K3 has no SFTP server. GUI tools that use SFTP (Finder, Cyberduck, FileZilla, Nautilus) cannot connect. Use the terminal.

### Back up

```bash
ssh root@<printer-ip> 'tar czf - -C /mnt/UDISK/printer_data config' > k3-config-backup-$(date +%Y-%m-%d).tgz
```

### Copy

The safe form works without SFTP or SCP:

```bash
for f in config/*.cfg; do
  cat "$f" | ssh root@<printer-ip> "cat > /mnt/UDISK/printer_data/config/$(basename "$f")"
done
```

With OpenSSH, `scp -O` uses the legacy SCP protocol and also works:

```bash
scp -O config/*.cfg root@<printer-ip>:/mnt/UDISK/printer_data/config/
```

### Restart

```bash
ssh root@<printer-ip> '/etc/init.d/klipper restart'
```

### Verify

```bash
curl -s http://<printer-ip>:7125/printer/info
```

Expected: `"state": "ready"`.

## Camera (optional)

The K3 camera is a Creality WebRTC camera, not an MJPEG stream. Fluidd cannot play it directly, so the repository includes a small player page and an installer.

Run this on the printer:

```bash
/usr/share/klippy-env/bin/python -c "import urllib.request;exec(urllib.request.urlopen('https://raw.githubusercontent.com/SinglerGold2/Creality_K3_Settings/main/scripts/install-camera.py').read())"
```

The installer writes the player to the printer's video folder and registers it in Moonraker with the printer's own address. No external server is needed. Re-run it if the printer's IP address changes. Reload Fluidd; the camera appears as "Creality CAM".

## Troubleshooting

| Symptom | What to do |
|---|---|
| Klipper stays in `startup` | Wait up to one minute; the host MCU needs time on the K3 |
| `Can not update MCU rpi config as it is shutdown` | Use `/etc/init.d/klipper restart`, not `FIRMWARE_RESTART` |
| CFS box shows `disconnect` | Check the box cable, then power-cycle the printer |
| Fluidd shows no macros | Reload the page; check the Klipper console for configuration errors |
| A macro is missing | Compare `docs/DESCRIPTIONS.md` with the Fluidd macro list |
| Klipper reports a config error | Restore the backup from step 1; the error text names the section |

## No warranty

This is a community configuration, not a Creality release. The author provides no warranty and accepts no liability for damage to the printer, failed prints, data loss or any other consequence. Use at your own risk.

## Notes

- `motor_control.cfg` is copied but not active. The include line in `printer.cfg` is commented out.
- The configuration expects the four-nozzle tool changer and the CFS-Nano. Do not install it on another K3 variant without checking the pin map.
- The firmware build in this repository is `2026-12-04`. A later firmware may replace these files during an update. Keep the repository version that matches your firmware.
