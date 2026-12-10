# Installation

This guide installs the configuration on a Creality K3 over SSH. The printer must be reachable in your network.

## Requirements

- Creality K3 (F039) with CFS-Nano and the four-nozzle tool changer
- SSH access as `root` (the Creality default; change it if you already use another password)
- Klipper, Moonraker and Fluidd running
- A terminal on your computer

Replace `PRINTER` in the commands with the printer address, for example `192.168.1.50`.

## 1. Back up the current configuration

Always do this first. The archive contains the complete `config` folder:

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

The K3 stores its configuration in `/mnt/UDISK/printer_data/config`. Copy all six files:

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

## 6. Fluidd macro settings (optional)

The repository also contains a ready-made Fluidd macro layout: seven categories, English aliases for 45 user macros and 85 hidden system macros.

Run these commands on your computer, not on the printer. They talk to Moonraker on port 7125; nothing is copied to the printer.

Save your current settings first, then apply:

```bash
PRINTER=192.168.1.50 python3 fluidd/save.py
PRINTER=192.168.1.50 python3 fluidd/apply.py
```

Reload Fluidd. To undo:

```bash
PRINTER=192.168.1.50 python3 fluidd/restore.py
```

The scripts only write the keys `fluidd.macros.stored`, `fluidd.macros.categories` and `fluidd.macros.expanded` in the Moonraker database. They do not change Klipper.

## 7. Revert

Restore the backup from step 1 and restart:

```bash
ssh root@$PRINTER 'cd /mnt/UDISK/printer_data && tar xzf - config' < k3-config-backup-YYYY-MM-DD-HHMM.tgz
ssh root@$PRINTER '/etc/init.d/klipper restart'
```

## Troubleshooting

| Symptom | What to do |
|---|---|
| Klipper stays in `startup` | Wait up to one minute; the host MCU needs time on the K3 |
| `Can not update MCU rpi config as it is shutdown` | Use `/etc/init.d/klipper restart`, not `FIRMWARE_RESTART` |
| CFS box shows `disconnect` | Check the box cable, then power-cycle the printer |
| Fluidd shows no macros | Reload the page; check the Klipper console for configuration errors |
| A macro is missing | Compare `docs/DESCRIPTIONS.md` with the Fluidd macro list |
| Klipper reports a config error | Restore the backup from step 1; the error text names the section |

## Notes

- `motor_control.cfg` is copied but not active. The include line in `printer.cfg` is commented out.
- The configuration expects the four-nozzle tool changer and the CFS-Nano. Do not install it on another K3 variant without checking the pin map.
- The firmware build in this repository is `2026-12-04`. A later firmware may replace these files during an update. Keep the repository version that matches your firmware.
