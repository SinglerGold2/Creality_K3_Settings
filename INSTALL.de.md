# Installation

Diese Anleitung installiert die Konfiguration auf einem Creality K3 über SSH. Der Drucker muss im Netz erreichbar sein.

## Voraussetzungen

- Creality K3 (F039) mit CFS-Nano und Vierdüsen-Wechsler
- SSH-Zugang als `root`; den Root-Zugang zuerst am Display freischalten, siehe Schritt 0
- Klipper, Moonraker und Fluidd laufen
- Ein Terminal auf dem Rechner

Ersetze `PRINTER` in den Befehlen durch die Adresse des Druckers, zum Beispiel `192.168.1.50`.

## 0. Root-Zugang am Drucker freischalten

Die Installation nutzt SSH als `root`. Am K3 muss der Root-Zugang zuerst am Display freigeschaltet werden.

1. **System** öffnen und **Root account** wählen.
2. **Root access** einschalten.
3. Den **Root Disclaimer** lesen, das Häkchen setzen und bestätigen.
4. Etwa 30 Sekunden warten. Ein Dialog zeigt **Account: root** und das Kennwort.
5. Danach zeigt die Seite Root account Konto, Kennwort, Fluid URL und Camera URL. Diese Zugangsdaten gelten für SSH.

Das Kennwort kann je Drucker verschieden sein. Immer das am Display angezeigte verwenden. Die Bilder zeigen einen Beispiel-Drucker; Adresse und Kennwort können abweichen.

![Systemmenü mit Root account](docs/images/root-1-system.jpg)
![Root access einschalten](docs/images/root-2-toggle.jpg)
![Root Disclaimer](docs/images/root-3-disclaimer.jpg)
![Kennwortdialog](docs/images/root-4-password.jpg)
![Root account mit Zugangsdaten](docs/images/root-5-credentials.jpg)

## Schnellinstallation (ein Befehl)

Der Drucker hat Python, aber kein `wget`, `curl` oder `tar`. Der Installer nutzt die Klippy-Python-Umgebung und braucht Internetzugang zu GitHub.

1. Einloggen: `ssh root@<Drucker-IP>`.
2. Ausführen:

```bash
/usr/share/klippy-env/bin/python -c "import urllib.request;exec(urllib.request.urlopen('https://raw.githubusercontent.com/SinglerGold2/Creality_K3_Settings/main/scripts/install.py').read())"
```

3. Mit `yes` bestätigen.

Der Installer ersetzt die sechs Dateien in `/mnt/UDISK/printer_data/config`, startet Klipper mit `/etc/init.d/klipper restart` neu und wartet auf `ready`. **Vorher die aktuelle Konfiguration sichern.** Klappt etwas nicht, die alten Dateien zurückkopieren und Klipper neu starten. Vor dem Ausführen `scripts/install.py` im Repository ansehen.

## Manuelle Installation

## 1. Aktuelle Konfiguration sichern

Die aktuelle Konfiguration vor der Installation sichern. Klappt etwas nicht, die Dateien zurückkopieren und Klipper neu starten. Das Archiv enthält den ganzen `config`-Ordner:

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

Der K3 legt seine Konfiguration unter `/mnt/UDISK/printer_data/config` ab. Alle sechs Dateien kopieren.

**Damit werden die vorhandenen `printer.cfg`, `gcode_macro.cfg`, `box.cfg`, `sensorless.cfg`, `printer_params.cfg` und `motor_control.cfg` ersetzt. Es gibt keine Zusammenführung und keine automatische Sicherung.**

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

## 6. Zurückstellen

Die Sicherung aus Schritt 1 zurücklegen und neu starten:

```bash
ssh root@$PRINTER 'cd /mnt/UDISK/printer_data && tar xzf - config' < k3-config-backup-JJJJ-MM-TT-HHMM.tgz
ssh root@$PRINTER '/etc/init.d/klipper restart'
```

## Windows: mit WinSCP kopieren

WinSCP funktioniert mit dem **SCP**-Protokoll. SFTP gibt es am K3 nicht, deshalb nicht die Standardeinstellung SFTP verwenden.

1. Das Repository als ZIP herunterladen und entpacken.
2. Den Root-Zugang am Display freischalten (Schritt 0).
3. In WinSCP eine Verbindung anlegen:
   - Dateiprotokoll: **SCP**
   - Hostname: IP des Druckers
   - Portnummer: 22
   - Benutzername: `root`
   - Kennwort: das am Display angezeigte
4. Verbinden und den Hostschlüssel nach Prüfung annehmen.
5. Linkes Fenster: den Ordner `config` aus dem entpackten Repository öffnen. Rechtes Fenster: `/mnt/UDISK/printer_data/config`.
6. Sichern: die sechs vorhandenen `.cfg`-Dateien auswählen und auf den PC herunterladen.
7. Die sechs `.cfg`-Dateien aus dem Repository-Ordner `config/` nach `/mnt/UDISK/printer_data/config` hochladen und das Überschreiben bestätigen.
8. Klipper neu starten: in WinSCP ein Terminal öffnen (**Befehle > Terminal öffnen**) oder PowerShell verwenden und ausführen:

```bash
/etc/init.d/klipper restart
```

9. In Fluidd prüfen, ob Klipper `ready` und die CFS-Box `connect` meldet.

Wenn das SCP-Protokoll scheitert, den Ein-Befehl-Installer über SSH oder Windows OpenSSH verwenden. In PowerShell:

```powershell
type config\printer.cfg | ssh root@<Drucker-IP> "cat > /mnt/UDISK/printer_data/config/printer.cfg"
```

## macOS und Linux: über SSH kopieren

Der K3 hat keinen SFTP-Dienst. GUI-Werkzeuge, die SFTP verwenden (Finder, Cyberduck, FileZilla, Nautilus), verbinden sich deshalb nicht. Das Terminal verwenden.

### Sichern

```bash
ssh root@<Drucker-IP> 'tar czf - -C /mnt/UDISK/printer_data config' > k3-config-backup-$(date +%Y-%m-%d).tgz
```

### Kopieren

Die sichere Form funktioniert ohne SFTP und ohne SCP:

```bash
for f in config/*.cfg; do
  cat "$f" | ssh root@<Drucker-IP> "cat > /mnt/UDISK/printer_data/config/$(basename "$f")"
done
```

Mit OpenSSH nutzt `scp -O` das klassische SCP-Protokoll und funktioniert ebenfalls:

```bash
scp -O config/*.cfg root@<Drucker-IP>:/mnt/UDISK/printer_data/config/
```

### Neustart

```bash
ssh root@<Drucker-IP> '/etc/init.d/klipper restart'
```

### Prüfen

```bash
curl -s http://<Drucker-IP>:7125/printer/info
```

Erwartet: `"state": "ready"`.

## Kamera (optional)

Die K3-Kamera ist eine Creality-WebRTC-Kamera, kein MJPEG-Stream. Fluidd kann sie nicht direkt abspielen, deshalb liegen im Repository eine kleine Player-Seite und ein Installer.

Auf dem Drucker ausführen:

```bash
/usr/share/klippy-env/bin/python -c "import urllib.request;exec(urllib.request.urlopen('https://raw.githubusercontent.com/SinglerGold2/Creality_K3_Settings/main/scripts/install-camera.py').read())"
```

Der Installer legt den Player im Video-Ordner des Druckers ab und trägt die Kamera in Moonraker mit der eigenen Adresse des Druckers ein. Ein externer Server ist nicht nötig. Bei einer neuen IP-Adresse erneut ausführen. Danach Fluidd neu laden; die Kamera erscheint als „Creality CAM".

## Fehlersuche

| Bild | Vorgehen |
|---|---|
| Klipper bleibt auf `startup` | Bis zu einer Minute warten; der Host-MCU braucht am K3 Zeit |
| `Can not update MCU rpi config as it is shutdown` | `/etc/init.d/klipper restart` verwenden, nicht `FIRMWARE_RESTART` |
| CFS-Box zeigt `disconnect` | Kabel prüfen, dann den Drucker vollständig neu starten |
| Fluidd zeigt keine Makros | Seite neu laden; Klipper-Konsole auf Konfigurationsfehler prüfen |
| Ein Makro fehlt | `docs/DESCRIPTIONS.md` mit der Fluidd-Liste vergleichen |
| Klipper meldet einen Konfigurationsfehler | Sicherung aus Schritt 1 zurücklegen; die Meldung nennt den Abschnitt |

## Keine Garantie

Dies ist eine Community-Konfiguration, keine Creality-Version. Der Autor übernimmt keine Garantie und keine Haftung für Schäden am Drucker, fehlgeschlagene Drucke, Datenverlust oder andere Folgen. Die Nutzung erfolgt auf eigenes Risiko.

## Hinweise

- `motor_control.cfg` wird mitkopiert, ist aber nicht aktiv. Die Include-Zeile in `printer.cfg` ist auskommentiert.
- Die Konfiguration erwartet den Vierdüsen-Wechsler und die CFS-Nano. Nicht ohne Prüfung der Pinbelegung auf eine andere K3-Variante übertragen.
- Der Firmware-Stand dieses Repositories ist `2026-12-04`. Ein späteres Firmware-Update kann diese Dateien ersetzen. Immer die zum Firmware-Stand passende Fassung verwenden.
