# Fluidd macro layout

`makros.json` contains the macro settings for Fluidd:

- seven categories
- 45 visible macros with English aliases
- 85 hidden system macros

Fluidd stores this in the Moonraker database under `fluidd.macros.stored`, `fluidd.macros.categories` and `fluidd.macros.expanded`.

## Save, apply, restore

```bash
export PRINTER=192.168.178.91
python3 sichern.py
python3 setzen.py
```

Reload Fluidd. To restore the previous settings:

```bash
python3 zuruecksetzen.py
```

`sichern.py` writes `vorher.json` with the current database values. `setzen.py` refuses to run without that file.

The scripts only touch the three `fluidd.macros.*` keys. Klipper is not changed, and no restart is needed.
