# Dokumentation – Raspi-Audiophonics-Case (moOde-Edition)

3D-druckbares Gehäuse für einen **Raspberry Pi 3B** mit aufgestecktem **Audiophonics DigiPi+ I2S** (WM8804G, S/PDIF-Interface), z. B. als Netzwerk-Streamer mit [moOde audio](https://moodeaudio.org/).

![Gehäuse geschlossen – USB-Seite mit moOde-Schriftzug](../assets/render_gehaeuse.png)

| Kapitel | Inhalt |
|---|---|
| [Stückliste](stueckliste.md) | Elektronik, Schrauben, Distanzbolzen, Werkzeug |
| [Drucken](drucken.md) | Druckdateien, Slicer-Einstellungen, Tipps |
| [Montage](montage.md) | Zusammenbau Schritt für Schritt |
| [Anpassen](anpassen.md) | Parametrisches Blender-Skript, STL-Export |

## Auf einen Blick
| | |
|---|---|
| Außenmaße geschlossen | 93 × 64 × 61,5 mm |
| Unterteil | 93 × 64 × 46,9 mm |
| Deckel (Haube mit Lippe und Säulen) | 93 × 64 × 20,8 mm (Haube 14,6 mm) |
| Wandstärke / Boden / Deckel | 2,5 / 2,5 / 3,0 mm |
| Material | ca. 65 g PLA |
| Druckzeit | ca. 5,5 h (Bambu Lab P1S, 0,2 mm Schicht) |
| Stützmaterial | nicht nötig |

## Aufbau
Zwei Teile, geteilt auf Höhe der Mitte der Koax-Buchse:

- **Unterteil:** Boden mit 4 Befestigungslöchern für den Pi (Schraubenköpfe von unten versenkt, flacher Boden), alle Pi-Anschlüsse, untere Hälften der DigiPi+-Buchsen.
- **Deckel:** Haube mit Lüftungsschlitzen und Steckpassung (Lippe nach unten), obere Hälften der DigiPi+-Buchsen, 4 innenliegende Säulen.

Durch die Teilung lassen sich Pi und DigiPi+ samt der weit überstehenden Buchsen von oben einsetzen. Der Deckel wird über die Säulen von oben mit den 20-mm-Distanzbolzen unter dem DigiPi+ verschraubt. Boden, Pi, DigiPi+ und Deckel bilden damit einen festen Verbund, Schraubdome in den Wänden gibt es nicht.

![Unterteil ohne Deckel](../assets/render_offen.png)

## Öffnungen
| Seite | Anschluss | Platine |
|---|---|---|
| USB-Seite | RJ45, 4× USB | Pi |
| USB-Seite | Toslink (optisch), Koax (S/PDIF), HDMI (I2S) | DigiPi+ |
| Pi-HDMI-Seite | Micro-USB (Strom), HDMI, 3,5-mm-Audio | Pi |
| SD-Seite | microSD mit Griffmulde, 2 Sichtlöcher Ø 2 mm für PWR (rot, links) / ACT (grün, rechts) | Pi |
| SD-Seite | Stromanschluss | DigiPi+ |
| GPIO-Seite | Fake-Kühlrippen mit eingraviertem moOde-Schriftzug | – |

![SD-Seite mit LED-Sichtlöchern und Pi-Anschlüssen](../assets/render_schriftzug.png)

## Höhen im Gehäuse
| | |
|---|---|
| Pi-Platine über Innenboden | 15 mm (Distanzbolzen) |
| Lichte Weite Pi-Oberseite → DigiPi+-Unterseite | 20 mm (Distanzbolzen) |
| Toslink / Koax / HDMI (DigiPi+) / Strom (DigiPi+) – Mitte über Pi-Oberseite | 27 / 28 / 25 / 27 mm |

Das Gehäuse hat keine Standfüße (siehe [Stückliste](stueckliste.md#optional) für aufklebbare Gummifüße).
