# Anpassen

Die gesamte Geometrie entsteht in [`build_case.py`](../build_case.py), einem Python-Skript für **Blender 5.x**. Das Skript baut die Szene bei jedem Lauf komplett neu. Änderungen deshalb immer im Skript machen, nicht direkt in der `.blend`.

## Skript ausführen
1. `Raspi_DigiPi_Gehaeuse.blend` aus dem Repository in Blender öffnen. Das Skript findet die Schriftart relativ dazu (`PROJECT_DIR`). Bei einer neuen, ungespeicherten Datei wird stattdessen das aktuelle Arbeitsverzeichnis verwendet.
2. In Blender im Text-Editor oder in der Python-Konsole ausführen:
   ```python
   exec(open("/pfad/zu/build_case.py").read(), {"__name__": "__main__"})
   ```
3. Ergebnis: Objekte `Unterteil` und `Deckel` (Collection `Gehaeuse`) sowie Referenzblöcke der Platinen und Buchsen (Collection `Referenz_Platinen`) zur Kollisionskontrolle.

Die Einheiten sind Millimeter (das Skript setzt `scale_length = 0.001`).

## Koordinaten
| Achse | 0 | Maximum |
|---|---|---|
| x | SD-Karten-Seite | 85 = USB/RJ45-Seite |
| y | Seite mit Pi-HDMI/Micro-USB/Audio | 56 = GPIO-Seite (Rippen + Schriftzug) |
| z | Innenboden | `PT` = 16,4 = Pi-Oberseite (Bezug aller Höhen) |

## Wichtige Parameter
| Parameter | Standard | Bedeutung |
|---|---|---|
| `WALL`, `FLOOR`, `LID_T` | 2,5 / 2,5 / 3,0 | Wand-, Boden-, Deckelstärke |
| `STANDOFF_PI`, `GAP_DI` | 15 / 20 | Höhe der Distanzbolzen |
| `LIP_CLEAR` | 0,25 | Spiel der Deckel-Lippe |
| `SCREW_CB_D`, `SCREW_CB_DEPTH` | 5,5 / 1,5 | Senkung der Bodenschrauben |
| `SCREW_L`, `POST_GAP` | 12 / 0,2 | Deckelschraube, Luft Säule → DigiPi+ |
| `TOS_*`, `COAX_*`, `DIHDMI_*`, `PWR_*` | – | Lage und Größe der DigiPi+-Buchsen |
| `LED_YS`, `LED_HOLE` | (11, 7) / 2,0 | LED-Sichtlöcher |
| `TXT`, `TXT_SIZE`, `TXT_D` | „moode“ / 22 / 0,8 | Schriftzug, Größe, Gravurtiefe |
| `GROOVE_*` | – | Fake-Kühlrippen |

Die Geometrie entsteht über nicht-destruktive Boolean-Modifier (Solver *Exact*). Die Schnittkörper liegen in eigenen Collections (`Cutter_*`, `Add_Deckel`). Die Reihenfolge der Modifier ist wichtig und im Skript festgelegt.

## Schrift
`assets/fonts/JosefinSans-Regular.ttf` ist eine statische Instanz (Gewicht 400) der Variable Font [Josefin Sans](https://fonts.google.com/specimen/Josefin+Sans), Lizenz: [SIL Open Font License](../assets/fonts/OFL.txt). Sie wurde mit fontTools erzeugt, dabei wurden die überlappenden Konturen entfernt. Die originale Variable Font würde Blender im Schnitt *Thin* laden, und die Überlappungen ergeben ein nicht-mannigfaltiges Netz.

## Nach Änderungen prüfen
- Unterteil und Deckel: 0 nicht-mannigfaltige Kanten (Edit Mode → *Select → All by Trait → Non Manifold*)
- keine Überschneidungen mit den `Ref_*`-Blöcken, außer den Bolzen im Boden (gewollt)

## STL exportieren
Für jedes Teil das ausgewertete Netz (mit allen Modifiern) als STL exportieren, z. B. *Datei → Exportieren → STL* mit „Nur Auswahl“ und angewandten Modifiern. Den **Deckel** vorher um 180° um die X-Achse drehen, damit er mit der Oberseite auf dem Bett liegt. Danach im Slicer neu slicen.
