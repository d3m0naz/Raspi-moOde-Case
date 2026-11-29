# Stückliste

## Elektronik
| Anz. | Teil | Hinweis |
|---|---|---|
| 1 | Raspberry Pi 3B | Gehäuse ist auf die Anschlusspositionen des 3B ausgelegt |
| 1 | [Audiophonics DigiPi+ I2S](https://www.audiophonics.fr/en/dac-and-interface-modules/audiophonics-digipii2s-digital-interface-wm8804g-for-raspberry-pi-spdif-i2s-tcxo-p-15821.html) (WM8804G, S/PDIF + I2S über HDMI) | wird auf die GPIO-Leiste gesteckt |
| 1 | microSD-Karte | z. B. mit [moOde audio](https://moodeaudio.org/) |
| 1 | Netzteil 5 V / 2,5 A mit Micro-USB | für den Pi |
| (1) | Netzteil für den Stromanschluss des DigiPi+ | optional, Spezifikation siehe Herstellerseite |

## Befestigung (M2.5)
| Anz. | Teil | Verwendung |
|---|---|---|
| 4 | Distanzbolzen M2.5 × **15 mm**, Innengewinde / Innengewinde | Pi auf dem Boden |
| 4 | Distanzbolzen M2.5 × **20 mm**, Außengewinde / Innengewinde (Außengewinde ca. 5–6 mm) | Gewinde unten durch das Pi-Loch in den 15-mm-Bolzen, oben trägt der Bolzen das DigiPi+ |
| 4 | Schraube M2.5 × **6 mm**, Linsenkopf ISO 7380 (Innensechskant), Kopf ≤ Ø 5 mm × 1,5 mm | von unten durch den Boden in die 15-mm-Bolzen |
| 4 | Schraube M2.5 × **12 mm**, Zylinderkopf ISO 4762 / DIN 912 (Innensechskant, Kopf Ø 4,5 mm) | von oben durch Deckelsäule und DigiPi+ in die 20-mm-Bolzen |

Die Längen ergeben sich so:

- **Bodenschraube M2.5 × 6:** Die Bodenlöcher sind von unten Ø 5,5 × 1,5 mm gesenkt, darüber bleibt 1 mm Boden. Damit greifen ca. 5 mm Gewinde in den 15-mm-Bolzen. Der Kopf darf höchstens 1,5 mm hoch sein, sonst steht er unten über und das Gehäuse wackelt. Ein Linsenkopf nach ISO 7380 (M2.5: Ø 4,7 × 1,4 mm) passt, ein Zylinderkopf (2,5 mm hoch) nicht.
- **Deckelschraube M2.5 × 12:** Die Säule reicht bis 0,2 mm über das DigiPi+. Unter dem Schraubenkopf liegen 5 mm massive Säule, 0,2 mm Luft und 1,6 mm DigiPi+-Platine, damit greifen ca. 5 mm Gewinde in den 20-mm-Bolzen. Die Deckelschraube ersetzt die normale Schraube des DigiPi+. Der Kopf sitzt in einer Bohrung von Ø 5,2 mm und ca. 16 mm Tiefe.

> Die meisten Distanzbolzen-Sets für den Raspberry Pi enthalten M2.5-Bolzen in 15 und 20 mm. Wichtig sind nur zwei Punkte: Unten muss die Bodenschraube in den 15-mm-Bolzen greifen können, und oben braucht der 20-mm-Bolzen ein Innengewinde mit mindestens 5 mm Tiefe für die Deckelschraube.

## Druck
| Menge | Material |
|---|---|
| ca. 65 g | PLA 1,75 mm (getestet: SUNLU PLA) |

## Werkzeug
- Innensechskantschlüssel **1,5 mm** (ISO 7380 M2.5) und **2,0 mm** (ISO 4762 M2.5). Für den Deckel einen Schlüssel oder Schraubendreher mit langem, dünnem Schaft (≥ 20 mm, Ø < 5 mm) nehmen, weil die Köpfe ca. 16 mm tief versenkt sind.
- Gabelschlüssel 5 mm oder Zange zum Halten der Distanzbolzen
- optional Bohrer Ø 2,9 mm zum Nacharbeiten der Löcher

## Optional
| Anz. | Teil | Hinweis |
|---|---|---|
| 4 | selbstklebende Gummifüße (z. B. Ø 8–10 mm) | Der Boden ist flach und hat keine Füße. Die Gummifüße schützen den Untergrund und dämpfen. |
