# Not-Halt am echten G1, 07.12.2026

10 V7-Aufzeichnungen (`v7_gelenkwinkel/`, Pose „Neben Box“, `--nachlauf 5`), je ein NOT-HALT mitten in der Fahrt.
Auslöser laut Nils: erst Controller (PS-Taste), dann Bedienoberfläche. Zuordnung aus den Ereignissen: Bei der
Bedienoberfläche bricht die Fahrt mit Grund `DISABLE` ab (sie sendet vor dem NOT-HALT `arms/enabled = false`),
beim Controller mit `abgebrochen`. Danach: 11-28-20 bis 11-31-41 Controller (5), 11-32-01 bis 11-33-32 Bedienoberfläche (5). Ein sechster, ungewollter Lauf an der Bedienoberfläche (11-33-50) wurde am 16.12.2026 auf Wunsch von Nils aus `v7_gelenkwinkel.zip` und `v8_real.zip` entfernt, damit je Auslöser 5 Läufe vorliegen.

Auswertung `v8_real/` (`v8_real_auswerten.py`, Stand 65aaaa0), Zeiten ab Ankunft der Not-Halt-Nachricht:

| Auslöser | n | kp = 0 nach (Median, Min–Max) | Zielbewegung endet nach | Nachlauf zum Ziel | Absacken |
|---|---|---|---|---|---|
| Controller | 5 | 103 ms (80–128) | 101 ms (81–108) | 7,8 mm (7,4–8,9) | 167 mm (108–256) |
| Bedienoberfläche | 5 | 121 ms (111–138) | 124 ms (100–126) | 9,9 mm (7,0–10,2) | 208 mm (98–272) |

Alle 10 Läufe `in_bewegung = 1` (0,45–0,53 rad/s vorher). Dazu kommen die zwei Läufe vom 04.12. (Ordner uni-2026-12-04).

Code-Stand am Roboter nicht mitgeschrieben (`summary.json`: commit unbekannt). Auswertung mit BA-Stable `6d519dc`.

## Handy (Bluetooth), 11:52–11:54, Handy-Seite v12 (im Text nicht verwendet)

5 weitere Läufe (11-52-49 bis 11-54-18), ausgelöst über die Handy-Seite. Auswertung `v8_real_handy_v12/`:
kp = 0 nach 113 ms Median (95–130), Zielbewegung endet nach 120 ms (95–133), Nachlauf 8,8 mm (6,8–10,1),
Absacken 215 mm Median (144–248). Die Zeit vom Druck am Handy bis zur Not-Halt-Nachricht fehlt noch: Das Zeitprotokoll
`data/eval/v8_handy/<start>/empfang.csv` war nicht im Upload.
Handy-seitige Zeiten derselben 5 Drücke: `v8_handy_v12_screenshot/` (vom Bildschirmfoto abgeschrieben, Foto liegt bei).
Klick bis Sendebeginn 282–663 ms, Schreiben 60–180 ms, also PC hat den Befehl spätestens 401–843 ms (Median 561 ms) nach dem Klick.

## Handy (Bluetooth), 14:32–14:35, Handy-Seite v13 (Not-Halt mit Vorrang, G1 PR #80) – diese Werte stehen im Text

5 Drücke im Messmodus, Zeitprotokoll des PCs `v8_handy/2026-12-07_14-32-50/empfang.csv`, Auswertung
`v8_handy_auswertung/` (`v8_handy_auswerten.py`): Klick bis Not-Halt-Nachricht 190 ms Median (177–204),
davon Warten am Handy 104 ms (78–124), Bluetooth hin 33 ms (27–61, Unsicherheit ±18–22 ms aus dem Uhrversatz),
PC bis Nachricht 43 ms (24–94).
3 der 5 Drücke mit V7-Aufzeichnung (14-34-10, 14-34-29, 14-34-56, Abbruchgrund DISABLE), Auswertung `v8_real_handy/`:
kp = 0 nach 135 ms Median (84–151), Nachlauf 11,2 mm (9,2–12,6), Weg danach 213 mm (165–241).
