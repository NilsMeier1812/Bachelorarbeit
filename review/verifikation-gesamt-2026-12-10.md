# Verifikation ganze Arbeit, 10.12.2026 (nach Gutachten 2, Stand 4f8e54f)

563 Satz-Beleg-Paare (`check.py --pairs`), drei unabhängige Opus-Verifier (je ein Drittel), Verifier-Prompt aus CLAUDE.md.
Ergebnis: **522 gedeckt, 41 teilweise, 0 nicht gedeckt** (09.12.: 570 Paare, 63 teilweise, 1 nicht gedeckt).

Sofort behoben (eigener Fehler aus der E8-Kürzung): 02:100, die 43 Freiheitsgrade nennen wieder den Grundkörper mit 29.

## Teilweise gedeckt

| Datei:Zeile | Begründung | Vorschlag |
|---|---|---|
| 01:47 | Durrani sagt „retargeting code“, Satz sagt „derselbe Code“ | „derselbe Retargeting-Code“ |
| 02:156 | Luo2026.03 beschreibt ein Versuchs-Setup, „nur Soll-Gelenkwinkel“ verallgemeinert | „In einer Arbeit am G1 übergab die gelernte Policy …“ |
| 03:75 | „Konsistenz“ steht nicht im Zitat Erez2015.14 | Beleg „self-consistency“ (S. 4399) ergänzen |
| 03:83 | „Dazu“ schreibt das ASAP-Vorgehen (He2025) Humanoid-Gym zu | „In ASAP wird dazu …“ |
| 03:99 | LeLidec sagt „time-stepping“, nicht „feste“ Zeitschritte | „Zeitschrittverfahren“ |
| 03:147 | Einschränkung „constrained systems“ fehlt | „auf Systemen mit Zwangsbedingungen“ |
| 03:185 | UnitreeSDK2PyG1-Beleg zeigt nur DDS-generierte Typen | enger formulieren |
| 03:186 | „Low-Level“ und „der G1 nutzt“ nicht im Zitat | „unitree_mujoco stellt LowCmd/LowState bereit“ |
| 03:207 | „ohne Container“ nicht im Zitat | als Voraussetzung des Bauens formulieren |
| 03:231 | Gleichsetzung Maschinenrichtlinie = 2006/42/EG ohne Beleg | Beleg MRL2006 Titelseite |
| 03:249 | Beleg nennt nur ISO 10218-1 | Teil 2 belegen oder auf Teil 1 beschränken |
| 03:250 | ISO/TS 15066: Zitat sagt nur „fixed on the ground“ | „nur am Boden fixierte Roboter“ |
| 03:260 | „Erst“ ISO 25785-1 nicht gedeckt | „Erst“ streichen oder Prather2025.01 dazu |
| 04:64 | „vergleichbar“ (ORBIT/mjlab) ist Wertung | streichen |
| 04:115 | Quelle „may“, Satz „oft“ | „kann … sein“ |
| 04:149 | MoveIt-Beleg auf „Planungsframeworks“ verallgemeinert | „In MoveIt …“ |
| 04:151 | CHOMP-Vorgehen auf „optimierungsbasierte Planer“ verallgemeinert | auf CHOMP beschränken |
| 04:181 | „auch über ROS nutzbar“ nicht belegt | Beleg ergänzen oder streichen |
| 04:189 | Rubber Hand und gedruckte Greifer nicht belegt | `% DB:`/Eigenleistung kennzeichnen |
| 04:218 | „dynamic“ fehlt | „unstrukturierten, dynamischen Umgebungen“ |
| 04:272, 04:324, 06:387, 08:610 | UnitreeMujoco: „current version“ fehlt | „in der aktuellen Version“ |
| 04:325 | „deckt nur die Teleoperation ab“ ist Wertung | als eigene Einordnung lassen |
| 04:328, 06:400 | Hu2026.02 „its“ ohne Bezug auf den Unitree-Regler | Hu2026.01 mitzitieren |
| 04:337 | „nur Choregraphe“ ist Vergleich über alle Arbeiten | als eigene Einordnung kennzeichnen |
| 06:162 | BSD-Bedingungen nur für Weitergabe im Quellcode belegt | „im Quellcode“ |
| 06:311 (2 Paare) | Rudin/ORBIT auf alle GPU-parallelen Simulatoren verallgemeinert | „etwa Isaac Gym und ORBIT“ |
| 06:566 | erste Satzhälfte Eigenaussage unter Prather-Cite | Satz teilen |
| 06:693 | Pot2009.06 nennt keine „grafische Umgebung“ | Pot2009.01 dazu |
| 07:140 | Bedingung „implicitfast“ fehlt, Folgerung eigene | Einschränkung ergänzen |
| 07:183 | „bis zu 64“ ist eigene Einstellung, Cite direkt dahinter | Cite hinter „V-HACD“ |
| 07:202 | Beleg nur Formel ohne Erläuterung | Doku-Satz zu Bitmasken ergänzen |
| 07:372 | Dreiecksnetz in LaValle nicht genannt | als Analogie kennzeichnen |
| 08:189 | „In der Literatur“, Zitat sagt Trainings-/Testumgebung | „In ASAP …“ |
| 08:507 | „im Container“ nicht im Zitat | HucebotG1Pilot.03/.05 dazu |
| 09:129 | PROFIsafe-F-Host auf „die Not-Halt-Kette“ verallgemeinert | enger an die Quelle |

Hinweise: mögliche Sekundärzitate (Zitate mit [n]) bei Villani2018.09 (250 mm/s über ISO/TS 15066) und 03:208, 04:83, prüft `schluss.py quellen`.
Preprint-Status Ding2026 steht in keinem Zitat (Angabe zur Quelle, im Zotero-Eintrag prüfen).
