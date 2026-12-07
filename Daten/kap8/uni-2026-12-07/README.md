# Not-Halt am echten G1, 07.12.2026

11 V7-Aufzeichnungen (`v7_gelenkwinkel/`, Pose „Neben Box“, `--nachlauf 5`), je ein NOT-HALT mitten in der Fahrt.
Auslöser laut Nils: erst Controller (PS-Taste), dann Bedienoberfläche. Zuordnung aus den Ereignissen: Bei der
Bedienoberfläche bricht die Fahrt mit Grund `DISABLE` ab (sie sendet vor dem NOT-HALT `arms/enabled = false`),
beim Controller mit `abgebrochen`. Danach: 11-28-20 bis 11-31-41 Controller (5), 11-32-01 bis 11-33-50 Bedienoberfläche (6).

Auswertung `v8_real/` (`v8_real_auswerten.py`, Stand 65aaaa0), Zeiten ab Ankunft der Not-Halt-Nachricht:

| Auslöser | n | kp = 0 nach (Median, Min–Max) | Zielbewegung endet nach | Nachlauf zum Ziel | Absacken |
|---|---|---|---|---|---|
| Controller | 5 | 103 ms (80–128) | 101 ms (81–108) | 7,8 mm (7,4–8,9) | 167 mm (108–256) |
| Bedienoberfläche | 6 | 121 ms (111–138) | 124 ms (100–126) | 8,9 mm (7,0–10,2) | 210 mm (98–272) |

Alle 11 Läufe `in_bewegung = 1` (0,45–0,53 rad/s vorher). Dazu kommen die zwei Läufe vom 04.12. (Ordner uni-2026-12-04).

Code-Stand am Roboter nicht mitgeschrieben (`summary.json`: commit unbekannt). Auswertung mit BA-Stable `6d519dc`.

## Handy (Bluetooth), 11:52–11:54

5 weitere Läufe (11-52-49 bis 11-54-18), ausgelöst über die Handy-Seite. Auswertung `v8_real_handy/`:
kp = 0 nach 113 ms Median (95–130), Zielbewegung endet nach 120 ms (95–133), Nachlauf 8,8 mm (6,8–10,1),
Absacken 215 mm Median (144–248). Die Zeit vom Druck am Handy bis zur Not-Halt-Nachricht fehlt noch: Das Zeitprotokoll
`data/eval/v8_handy/<start>/empfang.csv` war nicht im Upload.
Handy-seitige Zeiten derselben 5 Drücke: `v8_handy_screenshot/` (vom Bildschirmfoto abgeschrieben, Foto liegt bei).
Klick bis Sendebeginn 282–663 ms, Schreiben 60–180 ms, also PC hat den Befehl spätestens 401–843 ms (Median 561 ms) nach dem Klick.
