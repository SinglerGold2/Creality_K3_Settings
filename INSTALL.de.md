# Installation

Diese Anleitung installiert die Konfiguration auf einem Creality K3 über SSH. Der Drucker muss im Netz erreichbar sein.

## Voraussetzungen

- Creality K3 (F039) mit CFS-Nano und Vierdüsen-Wechsler
- SSH-Zugang als `root` (Creality-Standard; ein eigenes Kennwort funktioniert genauso)
- Klipper, Moonraker und Fluidd laufen
- Ein Terminal auf dem Rechner

Ersetze `PRINTER` in den Befehlen durch die Adresse des Druckers, zum Beispiel `192.168.1.50`.

## 1. Aktuelle Konfiguration sichern

Immer zuerst. Das Archiv enthält den ganzen `config`-Ordner:

```bash
PRINTER=192.168.1.50
ssh root@$PRINTER 'tar czf - -C /mnt/UDISK/printer_data config' > k3-config-backup-$(date +%F-%H%M).tgz
ls -l k3-config-backup-*.tgz
```

Das Archiv aufbewahren, bis ein Testdruck durchgelaufen ist.

## 2. Dateien herunterladen

```bash
git clone https://github.com/SinglerGold2/Creality_K3_Settings.git
cd Creality_K3_Settings
```

Ohne Git auf der Repository-Seite **Code > Download ZIP** wählen und entpacken.

## 3. Konfiguration kopieren

Der K3 legt seine Konfiguration unter `/mnt/UDISK/printer_data/config` ab. Alle sechs Dateien kopieren:

```bash
for f in config/*.cfg; do
  cat "$f" | ssh root@$PRINTER "cat > /mnt/UDISK/printer_data/config/$(basename "$f")"
done
```

`scp` scheitert am K3 oft, weil der SSH-Dienst kein SFTP bereitstellt. Die Form `cat | ssh` funktioniert ohne SFTP.

## 4. Klipper neu starten

```bash
ssh root@$PRINTER '/etc/init.d/klipper restart'
```

Auf dieser Firmware **kein** `FIRMWARE_RESTART` verwenden. Es kann scheitern mit:

```text
Can not update MCU rpi config as it is shutdown
```

Der Dienstneustart startet den Host-MCU sauber.

## 5. Prüfen

Etwa 30 Sekunden warten, dann Klipper abfragen:

```bash
curl -s http://$PRINTER:7125/printer/info
```

Erwartet: `"state": "ready"`. Dann die CFS-Box:

```bash
curl -s "http://$PRINTER:7125/printer/objects/query?box"
```

Erwartet: `"state": "connect"` und `"is_online": true`.

In Fluidd zeigt die Makroliste nach dem Neuladen die neuen Gruppen.

## 6. Fluidd-Makros (optional)

Das Repository enthält eine fertige Fluidd-Makroordnung: sieben Kategorien, englische Aliasse für 45 Benutzermakros und 85 ausgeblendete Systemmakros.

Die Skripte laufen auf deinem Rechner, nicht auf dem Drucker. Sie sprechen Moonraker auf Port 7125 an; auf den Drucker wird nichts kopiert.

Zuerst den aktuellen Stand sichern, dann anwenden:

```bash
PRINTER=192.168.1.50 python3 fluidd/save.py
PRINTER=192.168.1.50 python3 fluidd/apply.py
```

Danach Fluidd neu laden. Rückweg:

```bash
PRINTER=192.168.1.50 python3 fluidd/restore.py
```

Die Skripte schreiben nur die Schlüssel `fluidd.macros.stored`, `fluidd.macros.categories` und `fluidd.macros.expanded` in die Moonraker-Datenbank. Klipper bleibt unberührt.

## 7. Zurückstellen

Die Sicherung aus Schritt 1 zurücklegen und neu starten:

```bash
ssh root@$PRINTER 'cd /mnt/UDISK/printer_data && tar xzf - config' < k3-config-backup-JJJJ-MM-TT-HHMM.tgz
ssh root@$PRINTER '/etc/init.d/klipper restart'
```

## Fehlersuche

| Bild | Vorgehen |
|---|---|
| Klipper bleibt auf `startup` | Bis zu einer Minute warten; der Host-MCU braucht am K3 Zeit |
| `Can not update MCU rpi config as it is shutdown` | `/etc/init.d/klipper restart` verwenden, nicht `FIRMWARE_RESTART` |
| CFS-Box zeigt `disconnect` | Kabel prüfen, dann den Drucker vollständig neu starten |
| Fluidd zeigt keine Makros | Seite neu laden; Klipper-Konsole auf Konfigurationsfehler prüfen |
| Ein Makro fehlt | `docs/DESCRIPTIONS.md` mit der Fluidd-Liste vergleichen |
| Klipper meldet einen Konfigurationsfehler | Sicherung aus Schritt 1 zurücklegen; die Meldung nennt den Abschnitt |

## Hinweise

- `motor_control.cfg` wird mitkopiert, ist aber nicht aktiv. Die Include-Zeile in `printer.cfg` ist auskommentiert.
- Die Konfiguration erwartet den Vierdüsen-Wechsler und die CFS-Nano. Nicht ohne Prüfung der Pinbelegung auf eine andere K3-Variante übertragen.
- Der Firmware-Stand dieses Repositories ist `2026-12-04`. Ein späteres Firmware-Update kann diese Dateien ersetzen. Immer die zum Firmware-Stand passende Fassung verwenden.
