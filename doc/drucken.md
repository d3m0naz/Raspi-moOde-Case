# Drucken

## Dateien
| Datei | Verwendung |
|---|---|
| [`Raspi_DigiPi_Gehaeuse.3mf`](../Raspi_DigiPi_Gehaeuse.3mf) | Fertiges Bambu-Studio-Projekt: beide Teile auf einer Platte, Bambu-Standardprofile (0.20mm Standard, Generic PLA, P1S, Textured PEI) |
| [`stl/Unterteil.stl`](../stl/Unterteil.stl) | Unterteil, aufrecht (Boden aufs Bett) |
| [`stl/Deckel.stl`](../stl/Deckel.stl) | Deckel, bereits gedreht (Oberseite aufs Bett) |
| [`bambu/`](../bambu) | Optionale Filament- und Prozessprofile für SUNLU PLA |

Die STL-Dateien sind schon in Druckausrichtung gespeichert und lassen sich in jeden Slicer laden. Das Modell gibt es auch auf [MakerWorld](https://makerworld.com/de/models/3708965-raspi-moode-case), dort lässt es sich direkt aus Bambu Studio heraus drucken.

## Einstellungen (getestet)
Die 3MF-Datei ist mit den Bambu-Standardprofilen gespeichert, damit sie ohne zusätzliche Profile funktioniert. Selbst gedruckt wurde mit diesen Einstellungen:

| | |
|---|---|
| Drucker | Bambu Lab P1S, Düse 0,4 mm |
| Druckplatte | Textured PEI |
| Filament | SUNLU PLA 1,75 mm – 210 °C (1. Schicht 215 °C), Bett 55 °C |
| Schichthöhe | 0,20 mm |
| Wände / Füllung | 2 Wände, 20 % Füllung |
| Stützen | keine |
| Profil HQ | max. 100 mm/s – ca. 5 h 30 min, ca. 65 g |
| Profil Standard | max. 150 mm/s – ca. 5 h 15 min |

**Profile in Bambu Studio importieren:** *Datei → Importieren → Konfigurationen importieren…* und die JSON-Dateien aus `bambu/` wählen:
- `SUNLU_PLA_P1S.json` – Filament
- `SUNLU_0.20mm_HQ_P1S.json` – Prozess, langsamer, bessere Oberflächen
- `SUNLU_0.20mm_Standard_P1S.json` – Prozess, schneller

Mit anderen Druckern oder Slicern funktionieren übliche PLA-Einstellungen mit 0,2 mm Schichthöhe und 0,4-mm-Düse.

## Hinweise
- **Gravur:** Der Schriftzug ist 0,8 mm tief und auf eine 0,4-mm-Düse ausgelegt. Bei größeren Düsen leidet die Lesbarkeit.
- **LED-Sichtlöcher (Ø 2 mm):** Sie sitzen in einer senkrechten Wand und können beim Druck leicht zulaufen. Bei Bedarf vorsichtig mit einem 2-mm-Bohrer von Hand nacharbeiten.
- **Schraubenlöcher (Ø 2,9 mm):** Bei Bedarf mit einem 2,9- oder 3-mm-Bohrer nacharbeiten.
- **Steckpassung Deckel:** Die Lippe hat 0,25 mm Spiel. Wenn der Deckel zu stramm oder zu locker sitzt, den Wert `LIP_CLEAR` im Skript anpassen (siehe [Anpassen](anpassen.md)) oder die Lippe leicht anschleifen.
- Die Buchsenöffnungen liegen über der Teilungsfuge und bestehen je zur Hälfte aus Unterteil und Deckel. Die Kanten an der Fuge vor dem Zusammenbau entgraten.
