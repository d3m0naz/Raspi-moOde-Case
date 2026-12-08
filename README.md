# Raspi-moOde-Case

3D-druckbares Gehäuse für einen **Raspberry Pi 3B** mit aufgestecktem **AUDIOPHONICS DigiPi+ I2S** (WM8804G, SPDIF-Interface).
Parametrisch in Blender per Python-Skript modelliert, gedruckt auf einem Bambu Lab P1S.

Auch auf **MakerWorld**: [https://makerworld.com/de/models/3708965-raspi-moode-case](https://makerworld.com/de/models/3708965-raspi-moode-case)

![Gehäuse gedruckt und montiert](assets/IMG_4758.jpeg)

![Gehäuse geschlossen – USB-Seite und moOde-Schriftzug](assets/render_gehaeuse.png)

![Gehäuse geschlossen – SD-Seite mit LED-Sichtlöchern, Pi-Anschlüsse](assets/render_schriftzug.png)

![Unterteil ohne Deckel – Teilung auf Höhe der Koaxbuchse, DigiPi+ mit halb freiliegenden Buchsen](assets/render_offen.png)

**Ausführliche Dokumentation mit Stückliste, Druck- und Montageanleitung: [`doc/`](doc/README.md)**

## Eigenschaften
- Zweiteilig, geteilt auf Höhe der Koaxbuchsen-Mitte: Unterteil (93 × 64 × 46,9 mm) und Deckel-Haube mit Steckpassung (Lippe) und Lüftungsschlitzen. So lassen sich Pi + DigiPi+ samt überstehender Buchsen von oben einsetzen; Toslink, Koax, HDMI und Strom des DigiPi+ liegen je zur Hälfte in Unter- und Oberteil.
- Alle Anschlüsse zugänglich, mit Spiel für die Stecker:
  - **USB-Seite:** RJ45, 4× USB (Pi) · Toslink, Koax, HDMI (DigiPi+)
  - **Seite Pi-HDMI:** Micro-USB, HDMI, Audio (Pi)
  - **SD-Seite:** SD-Karte mit Griffmulde · Stromanschluss (DigiPi+) · 2 kleine Sichtlöcher Ø 2 mm für die Pi-LEDs (PWR/ACT)
- Fake-Kühlrippen auf der GPIO-Seite mit eingraviertem Schriftzug „mo**o**de“ im Stil von [moodeaudio.org](https://moodeaudio.org/) (Josefin Sans, mittleres „o“ 1,25× groß, ca. 45 × 12 mm). Schrift: `assets/fonts/JosefinSans-Regular.ttf` (SIL Open Font License, siehe `assets/fonts/OFL.txt`)
- Bodenbohrungen zum Verschrauben des Pi, Schraubenköpfe von unten versenkt – flacher Boden ohne Standfüße
- Deckel wird über 4 Säulen direkt mit den 20-mm-Distanzbolzen unter dem DigiPi+ verschraubt (Deckel, DigiPi+, Pi und Boden bilden einen festen Verbund)

## Aufbau im Gehäuse
| | Höhe |
|---|---|
| Pi auf Distanzbolzen | 15 mm |
| DigiPi+ auf Distanzbolzen über dem Pi (lichte Weite) | 20 mm |
| Toslink / Koax / HDMI (DigiPi+) / Strom (DigiPi+) über Pi-Oberseite | 27 / 28 / 25 / 27 mm |

## Benötigte Teile
- 4× Distanzbolzen M2.5, 15 mm (Pi) und 4× M2.5, 20 mm (DigiPi+)
- 4× Schraube M2.5 von unten durch den Boden in die Pi-Bolzen
- 4× Schraube M2.5 × 12 für den Deckel – von oben durch die Säulen und das DigiPi+ in die 20-mm-Bolzen (ersetzen die normalen Schrauben des DigiPi+; Bolzen mit Innengewinde oben)

## Drucken
Fertiges Projekt: **`Raspi_DigiPi_Gehaeuse.3mf`** in Bambu Studio öffnen – Unterteil und Deckel liegen bereits auf der Platte (Deckel mit der Oberseite nach unten). Keine Stützen nötig. Das Projekt ist mit den Bambu-Standardprofilen gespeichert (0.20mm Standard, Generic PLA, P1S, Textured PEI) und funktioniert so direkt. Selbst gedruckt wurde mit den eigenen SUNLU-Profilen unten.

| | |
|---|---|
| Drucker | Bambu Lab P1S, Düse 0,4 mm, Textured PEI Plate |
| Filament | SUNLU PLA 1,75 mm – 210 °C (1. Schicht 215 °C), Bett 55 °C |
| Profil | 0.20mm SUNLU PLA HQ (100 mm/s) – ca. 5 h 29 min, ca. 65 g |
| Alternativ | 0.20mm SUNLU PLA Standard (150 mm/s) – ca. 5 h 17 min |

Die SUNLU-Profile sind optional und liegen in [`bambu/`](bambu). Um sie in Bambu Studio dauerhaft verfügbar zu haben: *Datei → Importieren → Konfigurationen importieren…* und die JSON-Dateien wählen.
Einzelne STL-Dateien für andere Slicer: [`stl/`](stl).

## Anpassen
Die gesamte Geometrie entsteht in [`build_case.py`](build_case.py). Parameter (Wandstärke, Positionen der Anschlüsse, Spiel, Schriftgröße usw.) stehen am Anfang des Skripts bzw. im jeweiligen Abschnitt.

In Blender (5.x, Einheiten mm) im Text-Editor bzw. in der Python-Konsole ausführen:
```python
exec(open("/pfad/zu/build_case.py").read(), {"__name__": "__main__"})
```
Das Skript findet die Schriftart relativ zur geöffneten `Raspi_DigiPi_Gehaeuse.blend` (Variable `PROJECT_DIR`). Danach Unterteil und Deckel als STL exportieren (Deckel für den Druck um 180° um X drehen) und neu slicen.

## Dateien
| Datei | Inhalt |
|---|---|
| `build_case.py` | Parametrisches Blender-Skript |
| `Raspi_DigiPi_Gehaeuse.blend` | Blender-Datei mit Gehäuse und Referenzplatinen |
| `Raspi_DigiPi_Gehaeuse.3mf` | Bambu-Studio-Projekt (Bambu-Standardprofile) |
| `stl/` | Unterteil und Deckel, druckfertig ausgerichtet |
| `bambu/` | Filament- und Prozessprofile für SUNLU PLA auf dem P1S |
| `assets/fonts/JosefinSans-Regular.ttf` | Schriftart für die Gravur (SIL OFL) |

## Lizenz
Gehäuse, Skript, Profile und Dokumentation: [CC BY-SA 4.0](LICENSE) – Weitergabe und Veränderung erlaubt, mit Namensnennung und unter gleicher Lizenz.
Ausgenommen ist die Schriftart `assets/fonts/JosefinSans-Regular.ttf`: [SIL Open Font License 1.1](assets/fonts/OFL.txt).

moOde ist eine Marke des moOde-audio-Projekts, Raspberry Pi eine Marke der Raspberry Pi Ltd, AUDIOPHONICS und DigiPi+ sind Marken ihres Herstellers. Dieses Projekt steht in keiner Verbindung zu ihnen. Der Schriftzug ist dem moOde-Logo nur nachempfunden.
