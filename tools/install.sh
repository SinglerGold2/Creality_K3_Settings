#!/usr/bin/env bash
# Optional install helper for the Creality K3 configuration.
# It copies the six files and restarts Klipper.
set -euo pipefail
cd "$(dirname "$0")/.."

PRINTER=${PRINTER:-}
if [ -z "$PRINTER" ]; then
  read -r -p "Printer IP: " PRINTER
fi
[ -n "$PRINTER" ] || { echo "No printer address."; exit 1; }

echo "Printer: $PRINTER"
echo "This replaces printer.cfg, gcode_macro.cfg, box.cfg, sensorless.cfg,"
echo "printer_params.cfg and motor_control.cfg in /mnt/UDISK/printer_data/config."
echo "Back up your current configuration first."
read -r -p "Continue? [y/N] " ok
[ "$ok" = "y" ] || [ "$ok" = "Y" ] || { echo "Aborted."; exit 0; }

echo "Copying files"
for f in config/*.cfg; do
  cat "$f" | ssh "root@$PRINTER" "cat > /mnt/UDISK/printer_data/config/$(basename "$f")"
done

echo "Restarting Klipper"
ssh "root@$PRINTER" '/etc/init.d/klipper restart'

echo "Waiting for ready"
state=""
for i in $(seq 1 40); do
  sleep 2
  state=$(curl -s --max-time 4 "http://$PRINTER:7125/printer/info" | sed -n 's/.*"state": "\([^"]*\)".*/\1/p' || true)
  echo "  $i: ${state:-no answer}"
  [ "$state" = "ready" ] && break
  [ "$state" = "error" ] && break
done

if [ "$state" != "ready" ]; then
  echo "Klipper is not ready. Copy your old files back and restart Klipper."
  exit 1
fi

echo "Done. Check the CFS box:"
echo "  curl -s \"http://$PRINTER:7125/printer/objects/query?box\""
