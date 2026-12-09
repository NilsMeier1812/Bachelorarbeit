# Verifikation Satz gegen Beleg, ganze Arbeit (Probelauf Schlussprüfung, 09.12.2026)

Phase 4 nach CLAUDE.md: zwei neue Opus-Verifier ohne Anteil am Text, je Hälfte der Paare aus `check.py --pairs`
(Kap. 1–3: 269 Zeilen, Kap. 4–8 und Anhang: 301 Zeilen). Bewertet nur gegen die Zitate.
Ergebnis: 570 Paare, **506 gedeckt, 63 teilweise, 1 nicht gedeckt**. Korrekturen nur nach Rücksprache mit Nils.
Erledigt ohne Rückfrage: 02:142 (Bildunterschrift „Eigene Darstellung nach … Hu2026“) trug einen Sachbeleg statt `\ev{*}`, jetzt `\ev{*}` (reiner Quellenverweis).

Wiederkehrendes Muster: Das Zitat enthält nur „it“, „these elements“, „the standard“, der Bezug (z. B. ISO/TS 15066, EN 60204-1,
Cyclone DDS) steht im Satz davor in der Quelle. Behebung meist mechanisch: Beleg um den vorangehenden Satz erweitern.
Zweites Muster: abschwächende Wörter der Quelle fehlen im Satz („often“, „perhaps“, „usually“, „generally“, „currently“).

## Kap. 1–3 (32 teilweise, 1 nicht gedeckt)

| Datei:Zeile | Bewertung | Begründung | Vorschlag |
|---|---|---|---|
| 01:28 | teilweise | Zitat: Normen nicht für Humanoide ausgelegt; „verschärft“ ist Wertung. | „stellt sich besonders“ o. ä. |
| 02:15 | teilweise | „generally human-like“, Einschränkung fehlt. | „in der Regel menschenähnlich“ |
| 02:44 (Saeedvand2019) | teilweise | Vergleich mit Radrobotern steht im Satz davor in der Quelle. | Beleg erweitern |
| 02:48 | teilweise | Zitat „these elements“, Bezug im Satz davor. | Beleg erweitern |
| 02:70 | teilweise | „weil“ als Begründung nicht im Zitat. | zwei Sätze ohne Kausalität |
| 02:93 | teilweise | Zuordnung zum G1 EDU und „je Arm“ nicht im Zitat. | Unitree2026.03/.04 ergänzen |
| 02:99 (Unitree2026) | teilweise | Name „Dex3-1“ und G1-EDU-Zuordnung fehlen. | Beleg ergänzen oder Namen weglassen |
| 02:111 | teilweise | WaistPitch fehlt im Zitat. | Codezeile aufnehmen |
| 02:120 | teilweise | Unterstützungsliste des XR-Repos, „lassen sich am G1 betreiben“ geht darüber hinaus. | „Das Teleoperations-Repo unterstützt …“ |
| 02:132 (UnitreeSDK2Py) | teilweise | Beispiel betrifft einen Vierbeiner. | G1-Beleg (UnitreeSDK2PyG1) |
| 02:142 | nicht gedeckt | Hu2026.02 stützt die Bildunterschrift nicht. | **erledigt:** `\ev{*}` |
| 02:149 | teilweise | „alle drei Ebenen“ nicht im Zitat. | belegen oder streichen |
| 02:150 | teilweise | unitree_hg nur für Low-Level, DDS nicht genannt. | umformulieren, DDS gesondert belegen |
| 02:154 | teilweise | nur Feldnamen, Bedeutung ist Deutung. | Beleg ergänzen oder als Feldnamen formulieren |
| 02:167 | teilweise | „nicht bekannt“, „nur … nutzen“ verschärft. | „nutzt eine Arbeit ihn nur als Referenz“ |
| 02:198 | teilweise | Zahl 14 Armgelenke nicht im Zitat. | Codezeilen aufnehmen |
| 03:18 | teilweise | Satzfragment, „Ergebnisse“ statt „simulated data“. | Beleg erweitern |
| 03:39 | teilweise | Fragment definiert die Lücke nicht. | Tan2018.01 ergänzen |
| 03:46 | teilweise | „often“ fehlt. | „oft“ |
| 03:50 | teilweise | allgemeine Aussage, kein G1-Bezug. | G1-Bezug streichen |
| 03:57 | teilweise | „Vierbeiner“ nicht im Zitat, „ersetzt“ ist Deutung. | streichen bzw. „nutzt es in der Simulationsschleife“ |
| 03:85 | teilweise | Training in Isaac Gym steht in Gu2024.01/.03. | Beleg ergänzen |
| 03:105 | teilweise | „most prolific phenomenon“ ≠ „das wichtigste“. | abschwächen |
| 03:117 | teilweise | „perhaps“ fehlt. | „wohl der wichtigste“ |
| 03:148 | teilweise | „vor allem“ nicht im Zitat. | streichen |
| 03:187 | teilweise | Cyclone DDS steht nicht im Zitat. | Beleg erweitern, „95. Perzentil“ prüfen |
| 03:189 | teilweise | nur Abhängigkeitsliste. | „setzt Cyclone DDS voraus“ |
| 03:254 (Villani2018.09) | teilweise | ISO TS 15066 im Satz davor. | Beleg erweitern |
| 03:254 (Prather2025.05) | teilweise | „the standard“ ohne Namen. | Beleg erweitern |
| 03:273 | teilweise | EN 60204-1 nicht im Zitat. | Normbezug aus DGUV2015 |
| 03:281 (Caption) | teilweise | wie 03:273. | wie 03:273 |
| 03:290 | teilweise | ISO/TS 15066 nicht im Zitat. | Beleg erweitern |
| 03:309 | teilweise | Fallstudie verallgemeinert. | „der Fallstudie“ |

## Kap. 4–8 und Anhang (31 teilweise)

| Datei:Zeile | Bewertung | Begründung | Vorschlag |
|---|---|---|---|
| 04:38 | teilweise | Hu2026.01 nennt den G1 nicht. | G1-Beleg oder „Unitree-Roboter“ |
| 04:64 | teilweise | NVIDIA-Herkunft und „vom Training“ nicht im Zitat. | Zhao2026.01 anhängen, Wortlaut angleichen |
| 04:65 | teilweise | Erprobung auf dem G1 nicht belegt. | belegen oder streichen |
| 04:118 | teilweise | „verbreitet“ nicht belegt. | streichen |
| 04:124 | teilweise | hierarchische/einfache Hüllkörper nicht im Zitat. | andere Stelle oder Satz anpassen |
| 04:139 | teilweise | „für allgemeine Geometrien“ nicht in Pan2012.01. | streichen oder belegen |
| 04:143 | teilweise | Abstandsfelder nur für CHOMP. | „Dazu nutzt CHOMP …“ |
| 04:171 | teilweise | „an den Stützpunkten“ nicht im Zitat. | streichen oder belegen |
| 04:176 | teilweise | „currently“ (Stand 2014) wird „standardmäßig“. | Zeitbezug ergänzen |
| 04:181 | teilweise | Rubber Hand und G1-Einsatz nicht belegt. | Beleg ergänzen oder Eigenleistung |
| 04:245 | teilweise | Bezug „both sides“ im Satz davor. | Beleg erweitern |
| 04:266 | teilweise | HuCeBot als Urheber nicht im Zitat. | streichen oder belegen |
| 04:273 | teilweise | nur Zero-Shot-Transfer belegt. | zweiten Beleg aus Chi2025 |
| 04:293 (tab:stacks, G1Pilot) | teilweise | „keine physikalische“ Simulation nicht belegt. | Beleg oder „k. A.“/Eigenbefund |
| 04:317 | teilweise | „nur“ nicht im Zitat. | streichen |
| 04:327 | teilweise | „a Unitree humanoid robot“, nicht G1. | „Unitree-Humanoiden“ |
| 04:329 | teilweise | Zielgruppe und Ausschließlichkeit („nur“ für Nao) nicht belegt. | abschwächen |
| 06:95 | teilweise | ISO/TS 15066 im Satz davor. | Beleg erweitern |
| 06:162 | teilweise | Lizenz nennt mehrere Bedingungen. | alle Bedingungen nennen |
| 06:425 | teilweise | Ding2026.02 beschreibt Schutzhalt/Kategorie 0, nicht Not-Halt. | „am nächsten am klassischen Schutzhalt …“ |
| 06:442 | teilweise | Sturz nur für Abschalten beim Gehen belegt, nicht für Kategorie 1. | auf Kategorie 0 beschränken |
| 06:551 | teilweise | wie 06:95. | Beleg erweitern |
| 06:553 | teilweise | Sperren der dritten Stufe nicht belegt. | Beleg ergänzen |
| 06:555 | teilweise | Hardware-Not-Halt nur indirekt. | vorsichtiger formulieren |
| 06:608 | teilweise | Zitat richtet sich an Neueinsteiger. | „verlangt von Neueinsteigern …“ |
| 07:105 | teilweise | Quelle belegt nur die Möglichkeit, nicht das G1-Modell. | Eigenleistung mit `% DB:` |
| 07:282 | teilweise | ONNX nur für die Unitree-Policy belegt. | Beleg für WBC-AGILE oder Code-Verweis |
| 07:371 | teilweise | „usually“ fehlt, Übertragung auf Dreiecksnetz. | „meist“, Übertragung kennzeichnen |
| 07:447 | teilweise | glatte Verformung der Bahn nicht im Zitat. | Stelle aus Zucker2013 |
| 07:738 | teilweise | Pfadfolger, Kartenerzeugung nicht belegt. | belegen oder Eigenbefund |
| 09:119 | teilweise | verallgemeinert auf jeden zertifizierten Sicherheitsanspruch. | „(SIL/PL) für die Not-Halt-Kette“ |
