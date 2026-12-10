# Fluidd macro layout

`macros.json` contains the macro settings for Fluidd:

- seven categories
- 45 visible macros with English aliases
- 85 hidden system macros

Fluidd stores this in the Moonraker database under `fluidd.macros.stored`, `fluidd.macros.categories` and `fluidd.macros.expanded`.

Run the scripts on your computer, not on the printer. They talk to Moonraker on port 7125 and need Python 3. Nothing has to be copied to the printer.

## Save, apply, restore

```bash
export PRINTER=192.168.1.50
python3 save.py
python3 apply.py
```

Reload Fluidd. To restore the previous settings:

```bash
python3 restore.py
```

`save.py` writes `previous.json` with the current database values. `apply.py` refuses to run without that file.

The scripts only touch the three `fluidd.macros.*` keys. Klipper is not changed, and no restart is needed.
