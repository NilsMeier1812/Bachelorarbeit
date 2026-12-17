# To-do Nils: was nachzureichen ist

Gemeinsame Liste aller Kapitel-Threads (Wunsch Nils, 16.11.2026). Jeder Thread pflegt nur seinen eigenen Abschnitt,
vorher pullen. Abhaken mit `[x]`; die Antwort kann direkt in die Zeile oder in den Thread.
Kürzel verweisen auf die Fragen im jeweiligen Plan unter `review/plan-kap<N>.md`.

Umfang (Betreuerin, 23.11.2026): 60–80 Seiten inkl. Abbildungen und Tabellen, von der Einleitung bis vor das
Literaturverzeichnis. **Seit 10.12.2026 (Nils): 60–80 ist ein Vorschlag, harte Grenze 100 Seiten.** Kürzen optional.
Weitere Ergebnisse des Betreuertreffens vom 23.11.: `Richtlinien-BA.md` §12.

## Offen vor der Abgabe (Stand 16.12.2026 abends, main c497d62)

Aufgeräumt am 16.12.2026 (Wunsch Nils). Was noch zu tun ist, steht nur hier. Alle Punkte weiter unten sind abgehakt:
erledigt, durch spätere Entscheidungen überholt (Gliederung, Kapitelnummern, Messplanung, Versuchsnummern) oder bewusst
nicht umgesetzt. Die Abschnitte bleiben als Verlauf stehen.

- [x] **U10 Fehlende Funktionen in 5.2.2:** umformuliert als Aufzählung mit drei Punkten, Kommentar gelöscht (16.12.).
- [x] **Gegenlesen:** P6 (5.1), P8 (6.6), P9 (Abb. 6.11 und 6.14), Absatz zu den Halt-Stufen in 5.4.1 (zentrales Doc). Nils 17.12.: passt, letzte Änderungen in f169726/cb60801.
- [x] **Weißraum (W3–W5):** erledigt (Nils 17.12.: passt). mehr als 25 % frei auf S. 18, 43, 47, 70, 77, zwei Objekte auf S. 80 und 84
  (`python3 scripts/schluss.py floats` und `abstaende` nach `build.py`). Anhang zählt nicht.
- [x] **Ganz am Ende:** erledigt 17.12. (Nils), dein OK für `python3 scripts/schluss.py quellen --bereinigen` (löscht interne Kommentare in `evidence/`).
- [ ] **Formales:** Eigenständigkeitserklärung unterschreiben, Druck, Abgabe (Titelseite 17.12.2026).
- [x] Verweismarkierung aus (`\baverweisefalse`), 0 offene `\qf`/`\pruefen`, Abrufdaten in `zotero.bib`, GitLab-Stand 35bc59c, 0 Overfull (16.12.).

## Ganze Arbeit – Schlussprüfung vor der Abgabe (15.12.2026)

- [x] **⚠️ WICHTIG – Abkürzungen (Nils, 07.12.2026):** Ganz am Ende prüfen, dass **jede Abkürzung bei ihrer ersten
      Verwendung im Text einmal ausgeschrieben bzw. erläutert** wird (ganze Arbeit, Kap. 1–8 und Anhang). Erst prüfen,
      wenn alle Kapitel fertig sind, nicht vorher (Text ändert sich noch).
- [x] **⚠️ WICHTIG – Wortabweichungen (Nils, 08.12.2026):** Gleiche Dinge durchgängig mit einem Wort benennen, z. B. Handy
      vs. Smartphone. Erst eine Liste der Abweichungen erstellen, Nils einigt sich auf je ein Wort, dann ganze Arbeit angleichen
      (Begriffsregeln als Zeile in `scripts/stil-begriffe.txt`).
      Auch kleine Schreibabweichungen flaggen: Bindestrich/Leerzeichen/Zusammenschreibung (z. B. „3D-Druck“ vs. „3D Druck“),
      Groß-/Kleinschreibung und Zusammensetzungen (z. B. „Profil real“ vs. „Profil Real“ vs. „Real“).
- [x] **⚠️ WICHTIG – Quellen prüfen (Nils, 08.12.2026):** (1) Gründlich prüfen, dass alle Quellen existieren (Zotero-Eintrag,
      Metadaten, PDF vorhanden und richtig). (2) Gegenprüfen, dass das Exzerpierte (`evidence/`) wirklich in der Quelle vorkommt,
      und danach die Sätze im Text gegen die Belege prüfen. (3) Quellen reduzieren: Steht der Inhalt einer Quelle dort nur
      zitiert aus einer anderen, die ursprüngliche Quelle verwenden.
      (4) Die Quellen im Repo aufräumen: In `evidence/*.yaml` stehen sehr viele Kommentare (YAML-Kommentare und `kommentar:`-Felder,
      z. B. Arbeitsnotizen), die vor der Abgabe bereinigt werden. Zitate, Seiten, `kernaussage` und IDs bleiben unverändert.
- [x] **⚠️ WICHTIG – Abstände zwischen Kapiteln (Nils, 08.12.2026):** Abstände zwischen den Kapiteln (Kapitelanfänge, Weißraum,
      Seitenumbrüche, Abstände um Überschriften und Gleitobjekte) im fertigen PDF prüfen und angleichen.

- [x] **⚠️ WICHTIG – Höchstens eine Abbildung oder Tabelle pro Seite (Betreuerin, über Nils 09.12.2026):** Im fertigen PDF
      prüfen, dass auf keiner Seite mehr als ein Gleitobjekt (Abbildung oder Tabelle) steht, sonst umstellen. Erst ganz am
      Ende prüfen, wenn sich nichts mehr verschiebt, jetzt nichts umbauen.
- [x] **Abb. 1.2 darf wandern (Nils, 09.12.2026):** Abb. 1.2 (Aufbau der Arbeit, `fig:aufbau`) steht jetzt direkt nach dem
      Absatz mit dem ersten Verweis in 1.3. Fällt sie im fertigen PDF so zwischen zwei Seiten, dass Leerraum entsteht, darf sie
      innerhalb von 1.3 verschoben werden (z. B. zwischen die Absätze zu Kap. 2–4 und Kap. 5–8).
- **Probelauf 09.12.2026 (Thread „Schlussprüfungen vor Abgabe probeweise durchlaufen“):** Alle Punkte oben laufen jetzt per
      `python3 scripts/schluss.py` (nach `build.py`), Satz gegen Beleg weiter als Phase 4. Ergebnis und offene Wahlfragen im
      Claude-Doc des Threads, Verifier-Bericht in `review/verifikation-gesamt-2026-12-09.md`. Punkte bleiben offen bis zum echten Lauf.
- **Behoben 09.12.2026 (Nils: „fix alles“):** 63 Verifier-Befunde, Abkürzungen im Fließtext beim ersten Auftreten ausgeschrieben
      (in Tabellen/Abbildungen davor nur über das Verzeichnis), Wortvarianten vereinheitlicht (Regeln in `stil-begriffe.txt`),
      Kap. 8 mit drittem Abschnitt „Beiträge und Grenzen der Arbeit“, höchstens ein Gleitobjekt je Seite global per
      `\setcounter{totalnumber}{1}` in `ba-makros.tex` (kostet ca. 2 Seiten Weißraum, zum Zurücknehmen die drei Zeilen löschen).
      Offen bis Abgabe: Belegkommentare bereinigen (`schluss.py quellen --bereinigen`), Sekundärzitate Tobin/Todorov (Doc E5).

## Literaturverzeichnis (Thread „Literaturverzeichnis abgabefertig machen“, 09.12.2026)

Interne Zotero-Notizen (Feld *Extra*, z. B. „Freigabe Nils …“, „Vorschlag Claude …“) erscheinen nicht mehr im PDF:
`ba-literatur.tex` blendet sie beim Bauen aus, `zotero.bib` bleibt unverändert. Format nach FAPS-Leitfaden 5.1/5.5.2
(Nummern [n], DOI statt URL, „[Zugriff am: …]. Verfügbar unter: …“). Offene Punkte stehen orange im Verzeichnis.

- [x] **L1 Commit-Hash bei 7 GitHub-Quellen:** *In Zotero erledigt (Claude, 09.12., Freigabe Nils): URL `…/tree/<hash>` und Version gesetzt. Offen nur noch: Overleaf `zotero.bib` → Aktualisieren, dann abhaken.* URL in Zotero auf den zitierten Stand setzen (`…/tree/<hash>`), Hash steht schon
      am PDF im Quellen-Repo: UnitreeXRTeleop `817fb00`, UnitreeSDK2Py `814556d`, UnitreeMujoco `1eb6642`, HucebotG1Pilot `5346e52`,
      UnitreeRLMjlab `1425b15`, NvidiaGR00TWBC `1e1ec4f`, GalbotOpenWBT `a0154ca`. Claude kann das nach deinem Okay selbst
      eintragen. Danach Overleaf `zotero.bib` aktualisieren, die Markierung verschwindet von selbst.
- [x] **L2 Abrufdatum fehlt:** Inspire2024 (Handbuch beim Händler) und OMG2015 (DDS-Spezifikation) haben eine URL ohne
      Zugriffsdatum. Datum in Zotero eintragen oder die URL entfernen.
- [x] **L3 Unvollständige Einträge:** Kucuk2006 (Buchtitel, Herausgeber, Seiten des Sammelbands fehlen), Aristidou2009
      (als Bericht mit Institution und Berichtsnummer erfassen). Nach der Korrektur die Zeile in `ba-literatur.tex` löschen.
- [x] **L4 arXiv statt begutachteter Fassung:** Fu2024, Cheng2024, He2024 (CoRL 2024), Rudin2021 (CoRL 2021), Zhao2025 (SII 2026).
      Entscheiden, ob die Konferenzfassung zitiert wird (neuer Zotero-Eintrag, Belegseiten prüfen) oder arXiv bleibt.
      Danach die Zeile in `ba-literatur.tex` löschen.
- [x] L5 (optional, nicht markiert): Autorennamen aus GitHub-Kontennamen („kmammou“, „GalaxyGeneralRobotics (GALBOT,
      Tsinghua)“, „coal-library“) ggf. durch die Organisation bzw. Person ersetzen.

## Titelseite – Coverbild

- [x] T1: Foto des echten G1 für das Coverbild. Erledigt 07.12.: Nils hat das fertige Bild (Foto + MuJoCo) geliefert, liegt als Bilder/titelbild.jpg.

## Kapitel 1 – Einleitung

Entwurf: `Kapitel/01_Einleitung.tex` (25.11.2026). Plan mit Fragen E1–E5 zum Bearbeiten:
[Claude-Dokument Kapitelplan Kap. 1](https://claude.ai/artifact/4mAyMppsMTB2uLoj3k4X9D), Antwort in die letzte Spalte.

**Entscheidungen**
- [x] **E1 Forschungsfragen:** F3 ohne Bezug auf eine Nutzerbefragung, F4 als Entwurfsfrage „Wie lässt sich die Umgebung
      modular aufbauen?“ (Wortlaut im Plan). Hängt mit Kap. 5, P3 zusammen.
- [x] **E2 / Q1 Recherche freigeben:** 1–2 Quellen, dass Unternehmen Nutzen, Kosten und Risiko eines Humanoiden vor einer
      Anschaffung schwer abschätzen können (einziges „Quelle fehlt“ in Kap. 1). Gleiche Lücke wie in Kap. 5.1.
- [x] **E3–E5:** G1Pilot schon in 1.2 nennen (ja), Name der Umgebung erst nach deiner Wahl, Video nicht in der Einleitung.

**Angaben und Material**
- [x] Overleaf `zotero.bib` aktualisieren: siehe Kap. 5 (Afzal2021 wird jetzt auch in Kap. 1 zitiert).
- [x] **D1 Einstieg der Einleitung:** *erledigt 12.12., deine Fassung von V8b (Halbmarathon-Rekord) eingebaut, Varianten-Doc https://claude.ai/artifact/4wEAHdE5tcT3DaNH8j7GBo.*
- [x] **D1a zotero.bib:** *erledigt 12.12. (von dir aktualisiert).* in Overleaf `zotero.bib` aktualisieren und pushen (WorldAthletics2026, Beijing2026 fehlen). PDF Peking erledigt 12.12. (dein Druck, Text per OCR), Beleg angelegt, `\qf` entfernt.
- [x] **D2 Rückfragen aus der Durchsicht bis 5.1 (11.12.):** [Claude-Dokument Rückfragen](https://claude.ai/artifact/FApQHfsP6metCHeSsqMvKq), R1–R5 beantwortet und eingebaut (11.12.), offen nur P1–P6 gegenlesen.

## Kapitel 2 – Humanoide Roboter und der Unitree G1

Plan und Fragen: [Claude-Dokument Kapitelplan Kap. 2](https://claude.ai/artifact/1t2irkY9H1D4WeYmvxWfaC).
Entwurf: `Kapitel/02_Humanoide_G1.tex` (Überarbeitung 04.12.2026 nach deinen Punkten 1–6).

- [x] **F7 zotero.bib in Overleaf aktualisieren:** *erledigt, beide Keys lösen auf.*
- [x] **F1 Zwei Vorschläge freigeben:** *erledigt (Nils, 04.12.), alle Markierungen in 2.1–2.3 durch Zitate ersetzt.*
- [x] **F2 Ausstattung des Laborroboters:** *hinfällig (Nils, 04.12.): Laborroboter = G1 EDU, Tab. 2.2 entfernt.*
- [x] **F3 Unitree-Entwicklerdoku:** *erledigt ohne Doku: Zustände 4 und 501 stehen jetzt als Eigenleistung mit Code-Bezug
      (loco_client.py, Realtest), die Wirkung des Gewichts ist als „beschreibt das Beispiel nicht“ formuliert.
      Nach Nils (04.12.) darf die Entwicklerdoku ohne PDF zitiert werden, für Kap. 2 ist sie nicht mehr nötig.*
- [x] **F8 Quelle Rubber Hands (07.12.):** Für den Satz in 2.2 „Neben den Händen von Unitree …“ fehlt ein Beleg, dass Unitree
      die Rubber Hands anbietet (z. B. Produktseite oder Handbuch als PDF ins Quellen-Repo). Bis dahin steht dort `\qf{}`.
- [x] **F9 Abb. 2.1 wählen (07.12.):** Variante A (Striche, eingebunden) oder B (Flächen, `Bilder/tikz/g1-kinematik-variante-b.tex`).
- [x] **F5 optional:** Foto des Laborroboters nach `Bilder/kap2/g1-labor.jpg`. *Geliefert 10.12., als Abb. `fig:g1_foto` in 2.2 eingebaut.*

## Kapitel 4 – Fähigkeiten humanoider Roboter und verwandte Arbeiten

Entwurf: `Kapitel/04_Faehigkeiten_Verwandte_Arbeiten.tex`, Plan `review/plan-kap4.md`.

**Lesen und entscheiden**
- [x] **K1 Entwurf Kap. 4 lesen.** Danach folgt die inhaltliche Prüfung aller Sätze gegen die Belege (Schritt 5).
- [x] **K2 MuJoCo-Dokumentation als Quelle** (als PDF ins Quellen-Repo) für „MuJoCo kollidiert Meshes nur über ihre
      konvexe Hülle“: einverstanden? → *Betreuerin 23.11.: offizielle Websites und GitHub-Repos sind als Quelle erlaubt, mit Abrufdatum (GitHub zusätzlich Commit-Hash).*
- [x] **K3 Freigaben in `_Vorschläge`** für `tab:policies`: Zhao2026 (AGILE, gleich mit Kap. 7, E8), Zhang2025 (R2S2),
      Cadene2026 (LeRobot).
- [x] **K4 Recherche freigeben** für die offenen Lücken: Grenzen der Greifkraft (z. B. ISO/TS 15066), Bedienung über
      Gamepad/Smartphone.

**PDFs über die FAU** (ins Quellen-Repo `pdf/`, Name `Nachname_Jahr_Kurztitel.pdf`, dann kurz Bescheid)
- [x] **K5 Piazza2019** (Überblick Roboterhände) – am wichtigsten, für 4.2.4: Abwägung vielseitige Hand vs. einfacher,
      aufgabenspezifischer Greifer (Nils 16.11.). Ergänzend Billard2019, Controzzi2014.
- [x] **K6 Taktile Sensorik:** Dahiya2010, Kappassov2015.
- [x] **K7 Trochez2026** (PDF fehlt). Ma2017 und Mamou2009 siehe Kap. 7.

**Angaben und Material**
- [x] **K8 Foto** von Rubber Hands, Inspire FTP und gedruckter Hand nebeneinander (eigene Aufnahme) für 4.2.4. *Entfällt (10.12.): Fotos stehen in Kap. 6 (`fig:haende`), Marke in 4.2.4 entfernt.*
- [x] **K9 Kenndaten Hände:** Gewicht der Rubber Hands (Datenblatt/Quelle) und der Haken gewogen (bisher 0,15 kg geschätzt).

## Kapitel 5 – Handlungsbedarf, Anforderungen, Bewertungsmethodik

Plan: `review/plan-kap5.md`, bearbeitbar als Claude-Dokument https://claude.ai/artifact/1yNxU5TiVguZ9tJTpF8xFd (Fragen ganz oben, Antwort in die letzte Spalte; Claudes Rückfragen direkt darunter). Wichtigstes zuerst.

**Entscheidungen**
- [x] **Vorschläge P1–P7 nach dem Betreuergespräch** beantworten: Kap.-5-Dokument https://claude.ai/artifact/Pigwxc4wCMmMQajQLVK75B, Tab „Anpassungen nach Betreuergespräch“, letzte Spalte. Danach passe ich die .tex an.
- [x] **N1 Realversuche:** *ab etwa 23.11. quasi ständig; Abgabe 15.12.2026.* V2, V7, V11 fest eingeplant.
- [x] **N2 Zielwerte:** *„keine Ahnung“* → Claudes Vorschläge gelten (A3 ≥ 0,95 / ≥ 95 % · A4 ≤ 2 cm · A5 ≤ 100 ms / ≤ 1 s · A6 ≤ 60 min / ≤ 5). Nur widersprechen, wenn ein Wert falsch wirkt.
- [x] **N3 Nutzerstudie:** *entfällt (Betreuerin, 23.11.): technische Arbeit ohne Vorher-Vergleich, keine Umfrage.* Fragebogen und K6.4 fallen weg, Kap. 8 wird kürzer; V9 bleibt als technische Messung des Bedienaufwands (Vorschlag P1/P2).
- [x] **N5 Externes Projekt:** *keins, A7 bleibt Konzept.* Seit 23.11. (Betreuerin): Erweiterbarkeit wird nicht eigens nachgewiesen, sondern als Frage „wie modular?“ mit dem Docker-Container als Lösung geführt.
- [x] **Video als Ergebnis** (23.11., Betreuerin): erlaubt, aber nur sparsam.
- [x] **N7 Tabellen:** *wie empfohlen.*
- [x] **N8 Aufgabenstellung:** *keine.* Herleitung nur aus den Defiziten.
- [x] **N11 Messmittel:** *ja, Nils baut mit eigenem Agenten.* Prompt im Dokument (inkl. ausführlicher Armplaner-Messreihe).
- [x] **N12 Recherche:** *ja.* Claude recherchiert Q2, Q1, Q5, Q6 (Q3 falls N3 ja).

**Angaben und Material**
- [x] **N4 Referenz-PC:** nur Prozessor, Arbeitsspeicher, Grafikkarte, Betriebssystem des PCs, auf dem die Simulation läuft (kein Benchmark, kein zweiter PC).
- [x] **N10 Videodreh** (Datenbasis V2): Ablauf von Nils am 09.12. geliefert, steht in 7.2.2.
- [x] **N9 Realtests Oktober:** *nur „alle Funktionen funktionieren“, kein Protokoll* → V2 wird neu mit Protokoll gemacht.

- [x] **PDFs Recherche Kap. 5:** *hochgeladen 16.11.* Claude hat die fünf Einträge mit Nils' Erlaubnis nach „Bachelorarbeit“ verschoben,
      Citation Keys gesetzt und exzerpiert (Pitonakova2018, Bender2021, Afzal2021, DINENISO13850, Valori2021); Norm-Eintrag auf DIN-Fassung 2016-05 umgestellt.
- [x] **Optional ISO 13855:2024** (Gesamtreaktionszeit T, Sicherheitsabstand; `_Vorschläge` G3SXHFSB): PDF über FAU/UB (DIN Media), ins Quellen-Repo, freigeben. Nur nötig, wenn 5.2 die Norm direkt zitieren soll; die Kernaussage ist über DGUV2015 schon belegt.
- [x] **Overleaf:** `zotero.bib` → *Aktualisieren* und pushen, sonst kennt LaTeX die fünf neuen Keys nicht.

**Durchführen**
- [x] Messmittel mit dem Build-Prompt aus dem Dokument bauen lassen, vor dem 23.11.
- [x] Realversuche ab 23.11.: Punkte im Dokument (V7, V2, V11, V5, je dreimal; Nutzerstudie entfällt seit 23.11.); Protokollblätter kommen vorher von Claude.
- [x] Festen Code-Stand im G1-Repo markieren (Tag), an dem alle Messungen laufen (gleich mit Kap. 7, E4).

## Kapitel 6 – Konzept der Umgebung

Plan: `review/plan-kap6.md` (Fragen in Abschnitt 8).

**Angaben und Material**
- [x] **K3 Quellenlücken ganze Arbeit (Suche 09.12., Thread Konzept):** (a) Overleaf: `zotero.bib` aktualisieren und pushen (neu: HucebotG1PilotLizenz, Zhang2025, Cadene2026, Kritzinger2018, Lechler2019). (b) Freigeben oder verwerfen in `_Vorschläge`: Berx 2022 und Liu 2022 (Kap. 1, Hürden bei der Robotik-Einführung, nur Cobots), Wan 2023 und Dall'Alba 2025 (Kap. 4, Gamepad-Bedienung), Sarter 1995 und Norman 1983 (Kap. 5, Modusfehler). (c) PDFs über FAU/Browser ins Quellen-Repo: Lechler2019, Kritzinger2018 (beide frei), VDI/VDE 3693, ISO 10218-1/-2:2025, ISO/TS 15066, Piazza2019 (frei), Controzzi2014, Ma2017, Dahiya2010, Kappassov2015. (d) Unitree-Support als PDF drucken: Fernbedienung/Dämpfung (L23), arm_sdk-Gewicht und Taille (L24/E5), Rubber Hands, Sicherheitshinweise G1.
- [x] **K4 No-Code/Low-Code vor 5.1 einführen:** erledigt 11.12. mit Hirzel2023 (Abschnitt Laienbedienung in Kap. 4, Bezug in 5.1).
- [x] **K5 Overleaf `zotero.bib` aktualisieren und pushen (11.12.):** neu Hirzel2023, Shi2025, AgiBot2026, sonst stehen im PDF nur die Keys.
- [x] **K1 „Fehlende Funktionen“ in 5.2.2 verfeinern (dein Overleaf-Kommentar 03.12.):** dein Input, was dort stehen soll. Bis dahin bleibt der Punkt unverändert.
- [x] **K2 BSD-3-Clause erklären:** *ja, Lizenztext als Quelle HucebotG1PilotLizenz direkt freigegeben (09.12.), Satz in 5.2.1 eingebaut.*
- [x] **N5 Liste der Lauf-Policies** *(10.12.: keine verworfen, Text sagt nur das, ohne Gründe oder Liste)*, die du gefunden und verworfen hast, je Policy kurz: Herkunft, warum genommen
      oder nicht (Lizenz, lief in MuJoCo, Arme frei, …). Für 6.2.3 und `tab:policies` in 4.1 (zugesagt seit 09.11.).
- [x] **N8 Unitree-Entwicklerdoku:** *erledigt (Betreuerin, 23.11.): die Unitree-Support-Website darf mit Abrufdatum
      zitiert werden, ein offizielles Doku-PDF ist nicht nötig.* Für den wörtlichen Beleg braucht es nur noch einen
      Ausdruck der Seiten (Browser „Drucken → als PDF“, Datum im Dateinamen) im Quellen-Repo, siehe CLAUDE.md
      „Websites und GitHub-Repos als Quelle“. Alte Beschreibung zur Orientierung:
      Seiten zu den Zuständen
      des Onboard-Reglers (FSM, Damp/Preparation/Walk), zur Arm-Schnittstelle `arm_sdk` (Gewicht, Wirkung auf die
      Taille), zum Laufdienst (LocoClient) und zur Fernbedienung. Im Browser „Drucken → als PDF“, ins Quellen-Repo
      `pdf/` hochladen. Für Kap. 2.3, 3.4.3, 6.2.3, 6.3.1, 6.3.3.
      Löst in Kap. 6 die zwei „Quelle fehlt“-Stellen L23 (Fernbedienung) und L24 (arm_sdk).
      Suchhinweis (23.11., P16): auf support.unitree.com im G1-Entwicklerteil nach „arm_sdk“ suchen. Belegt werden muss,
      dass die Arme über `rt/arm_sdk` mit einem Gewicht zwischen Onboard-Regler und eigener Steuerung übergeblendet
      werden und dass das auch die Taille betrifft. Notlösung: offizielles Beispiel `g1_arm_sdk_dds_example.cpp`.
- [x] **N8 Benutzerhandbuch G1:** die hochgeladene Fassung ist eine Kopie von manualslib.com. Besser die Originaldatei
      von Unitree laden; dann lege ich den Zotero-Eintrag an.
      Suchhinweis (23.11., P15): auf unitree.com bzw. support.unitree.com nach „G1 User Manual“ suchen. Gebraucht für
      die Fernbedienung als unabhängige Dämpfung (6.3.2). Notfalls geht die manualslib-Kopie.
- [x] **N6 Doku deiner Realtests** (Datum, was getestet, was beobachtet, Fotos/Videos), z. B. Test mit schlaffer Taille
      am 15.10. Für Kap. 8 (gleich mit Kap. 5, N9); in 6.3.3 steht der Realtest seit 23.11. nicht mehr (P17).

**Entscheidungen**
- [x] **N2 Entwurfsgrundsätze** in der Kapiteleinleitung (Erklärung im Thread): einverstanden? *ja (10.12.)*
- [x] **N10 Nachweis der Erweiterbarkeit (8.4.1):** *entfällt in dieser Form (Betreuerin, 23.11.):* kein Nachweis, sondern Frage „wie modular?“ mit dem Docker-Container als Lösung. Siehe Kap. 5, N5.
- [x] **Abb. 5.4 Betriebszustände** (`fig:betriebszustaende`, Kapitel/06_Konzept.tex ab Zeile ~420, Grafik „Stopp, Not-Halt und Voll-Notaus im Realbetrieb“): du willst sie noch anpassen bzw. prüfen (Nils, 10.12.). Bis dahin ändert kein Thread etwas daran.
- [x] **Voll-Notaus in der Bedienoberfläche** (23.11.): Text und Abb. 6.3 sind angepasst. → Code ist in BA-Stable @ 6a40e47 (Knopf VOLL-NOTAUS 1,5 s halten), Datenbasis-Kommentar nachgetragen (24.11.).

## Kapitel 7 – Umsetzung

- [x] **U1 Code: Abläufe in der Simulation Schritt für Schritt (Durchsicht 11.12.):** Erledigt 16.12. (G1 a83a52b, BA-Stable 0580461). In G1 voreingestellt `G1_SEQUENCE_MODE` Sim = auto. Der Text (6.x Posen/Abläufe, Tab. Sim/Real) geht schon davon aus, dass auch die Sim vor jedem Schritt auf „Weiter“ wartet. Nach der Code-Änderung BA-Stable-Hash nachziehen.

Plan zum Bearbeiten und Kommentieren: [Claude-Dokument Kapitelplan Kap. 7](https://claude.ai/artifact/TTAF3ZjZz9Esuakvih5DzC),
Entscheidungen ganz oben (Antwort direkt unter den Punkt). Markdown-Stand vom 16.11. auf Branch `claude/project-thread-jepdj5`.

- [x] **E11 Befehlsdauer (07.12.):** Das \qf zur Wirkung der Befehlsdauer am Onboard-Regler (Unitree-Entwicklerdoku) ist auf deinen Wunsch nur auskommentiert (`07_Umsetzung.tex`, Satz „…länger als 0,5\,s ausbleibt.“). Vor Abgabe wieder einkommentieren oder mit Quelle belegen.

**Entscheidungen**
- [x] **E1 Gliederung:** *wie empfohlen (24.11.)*
- [x] **E2 Umfang:** *Seitenbudget 24.11.: 15 S. Endfassung inkl. Abbildungen, Entwurf 20–40 % darüber*
- [x] **E3 Bezug zum Quelltext:** *keine Programm- und Dateinamen im Text, Funktionsnamen wie „der Armplaner“ sind ok (24.11.)*
- [x] **E4 Fester Code-Stand:** *am Planer ändert sich vermutlich nichts, Branch „BA-Stable“ angelegt (24.11.), Abgleich läuft über den Koordinator*
- [x] **E6 Messwerte:** *wie empfohlen, Kap. 8 misst neu (24.11.)*
- [x] **E8 Freigaben in `_Vorschläge`:** *Zhao2026 freigegeben und belegt (03.12.), RFC 2104 als Krawczyk1997 belegt (03.12.). Mamou2009 entfällt, V-HACD wird über das GitHub-Repo belegt.*
- [x] **E10 Sieben neue Quellen freigeben (03.12.):** in `_Vorschläge`, PDFs hängen schon dran: coal, mujoco-scene-editor,
      V-HACD, Python-Glossar (GIL), Web Bluetooth, rviz, visualization_msgs. In die Sammlung „Bachelorarbeit“ verschieben
      (oder mir im Thread schreiben, dass ich sie selbst verschiebe), dann ersetze ich die sechs Markierungen in Kap. 7. *Nils hat freigegeben, in „Bachelorarbeit“ verschoben (03.12.).*
- [x] **E9 Smartphone:** *nur das Prinzip, keine Anleitung, keine echten Bedienschritte (24.11.)*

**Angaben und Material**
- [x] **E5 Unitree-Entwicklerdoku als PDF:** Zitieren ginge auch als Website, aber Belege (`\ev{}`) entstehen nur aus PDFs.
      Deshalb bitte die Seiten als PDF speichern (G1 Basic Services, Arm-Schnittstelle, Sport/Loco-Dienste, gleiche Seiten
      wie Kap. 6, N8) und ins Quellen-Repo `pdf/` laden. Für 7.2.1, 7.3.2, 7.4.1.
- [x] **E5 Szenen-Editor:** *README am Tag v0.1.3 selbst gesichert, Eintrag in `_Vorschläge` (03.12., siehe E10).*
- [x] **PDFs über die FAU:** ~~Mamou2009~~ (entfällt 03.12.) und Ma2017 (OpenHand, IEEE, schon freigegeben, PDF fehlt).
- [x] **Szenen:** *keine Szene bildet einen echten Arbeitsplatz ab, im Text meist AP_1 verwenden, weil am vollständigsten (24.11.)*
- [x] **Haken-Hand:** *rund 110 g gesamt, nicht ganz sicher (24.11.), im Text als Schätzwert kennzeichnen*

**E7 Bildschirmfotos und Fotos für Kap. 7** (24.11., alles in einem Rutsch). Bitte in hoher Auflösung nach
`Bilder/kap7/` legen (Bildschirmfotos in voller Größe, Zuschnitt und Beschriftung mache ich), Dateiname wie in Klammern.
Pflicht wird sicher verwendet, Reserve nur, wenn Platz ist.
- [x] **Pflicht: Demo-GUI Gesamtansicht** in der Simulation mit AP_1, Roboter steht (`demo-gui-gesamt.png`). Für 7.6.1.
- [x] **Pflicht: Demo-GUI mit Not-Halt und Voll-Notaus** gut sichtbar, gern im Realbetrieb (`demo-gui-notaus.png`). Für 7.6.1.
- [x] **Pflicht: MuJoCo-Fenster mit Szene AP_1** *(10.12.: Bildschirmfoto Szene A5 geliefert, als `Bilder/kap7/szene-mujoco.jpg` eingebaut, nur MuJoCo ohne RViz, Text und Caption angepasst)* und daneben RViz mit demselben Weltmodell (`szene-mujoco-rviz.png`). Für 7.2.3.
- [x] **Pflicht: Foto des realen G1 mit Inspire-Hand und mit Haken-Hand** (`hand-inspire.jpg`, `hand-haken.jpg`). Für 7.5. Erledigt 10.12.: Fotos der Hände ohne Roboter (Inspire von vorne, Haken seitlich), zugeschnitten in Abb. 6.12.
- [x] **Reserve: Startmenü** mit den Umgebungs-Kacheln (`startmenue.png`). Für 7.1.
- [x] **Reserve: Demo-GUI Ansicht „Controller“** mit der Gamepad-Belegung (`demo-gui-controller.png`). Für 7.6.2.
- [x] **Reserve: Smartphone-Bedienung**, ein Bildschirm mit verbundenem Roboter (`smartphone.png`). Für 7.6.3.
- [x] **Reserve: Dialog „Neue Hand anlegen“** mit erkannter Montage (`hand-anlegen.png`). Für 7.5.2.
- [x] **Reserve: Szenen-Editor** mit geöffneter Szene AP_1 (`szenen-editor.png`). Für 7.2.3.
- [x] **Reserve: Planer in RViz**, Hand fährt um ein Hindernis, geplante Bahn sichtbar (`planer-bahn-rviz.png`). Für 7.4.3.

**Rückmeldung 26.11.** (Tab „Rückmeldung 26.11.“ im Kapitelplan, je Punkt Feld „Deine Antwort“)
- [x] **P1–P9:** *beantwortet 26.11., eingearbeitet im Kapitelplan (Abschnitt „Festlegungen aus der Rückmeldung vom 26.11.“)*
- [x] **P4 Kollision der Greifobjekte:** Prompt für deinen Agenten im Tab „Rückmeldung 26.11.“ bzw. `/mnt/project-files/kap7/prompt-greifobjekte-kollision.md`. Danach BA-Stable neu setzen und Hash melden.
- [x] **P7 Planer-Studie:** Ergebnisse schicken, dann entscheiden wir über „gewolltes Berühren“ im Text.
- [x] *(optional)* **P5 Policy-Werkzeug:** nur, wenn nach den Messungen Zeit bleibt. Für die Arbeit eher Komfort als zusätzliche Aussage.

**Entwurf 27.11.** (Lesefassung https://claude.ai/artifact/4pVHGCeMJg3vQ4wmyVP895, 23 S.; Rückfragen stehen dort als [PRÜFEN])
- [x] **D1 PR #61/#62 mergen und BA-Stable neu setzen:** 7.2.2 (Greifobjekte über Quader) und 7.4.3/7.4.4 (Zielprüfung an exakter Geometrie, Startbahn 30 cm) sind schon auf diesem Stand geschrieben. Neuen Hash nennen. → Erledigt 27.11.: BA-Stable = c50a8bf, alle Fundstellen in Kap. Umsetzung darauf umgestellt, PR-Markierungen entfernt.
- [x] **D2 Real-Abbild ohne OMPL:** Im Real-Container fehlt die Planungsbibliothek, der Bahnplaner nimmt dort seinen eingebauten Rückfallweg. Gewollt? → Erledigt 27.11.: OMPL wird nirgends importiert, der Planer nutzt seinen eigenen RRT-Connect. Rückfrage aus dem Text gestrichen. Nils hat OMPL am 27.11. aus dem Code entfernt, im Text kein Thema.
- [x] **D3 Realbetrieb ohne Weltmodell:** Die Szenenanbindung startet nur in der Simulation, real prüft der Armregler also nur Körper und Arme. So gewollt?
  → Nils 27.11.: ja, ohne Umfelderfassung (LiDAR zu aufwendig) kein Ausweichen real. Als Begründung in den Text übernommen.
- [x] **D4 Haken-Hand wiegen:** Text sagt rund 110 g (Schätzwert), das Hand-Profil trägt 0,15 kg je Hand. Je Hand oder beide?
      *Stand 27.11.: Text sagt 55 g je Hand (deine Angabe), Profil noch 0,15 kg. Seit eb38574 geht die Masse real in die Schwerkraftvorsteuerung ein, also bitte wiegen und im Profil eintragen.* *55 g je Hand laut Nils (03.12.), im Text.*
- [x] **D5 BA-Stable nachziehen:** Abschnitt Roboterhände beschreibt den Handtausch am realen Roboter nach Commit eb38574. Wenn die Tests durch sind und BA-Stable weiterzieht, kurz Bescheid geben, dann stelle ich die Fundstellen um.
  → Nils 27.11.: ca. 55 g je Hand, im Text eingetragen. Offen nur noch: Hand-Profil im Code (0,15 kg) angleichen oder Abweichung begründen.
- [x] **D5 Kurz bestätigen:** ~~nur der Ersatzregler liest die Reservefelder (Fußkräfte)~~ (erledigt 02.12.: laut Code liest sie kein Knoten, Sätze gestrichen); Kran-Beobachtung 21.10. (Knielast als Gehfreigabe); Begründung der Geh-Grenzen 0,4 / 0,3 / 0,4; Taillen-Gains real im Code als „ungeprüft“ markiert.
- [x] **D6 Kürzen (optional seit 10.12., Grenze 100 S.):** Entwurf 23 S. statt Ziel 15 (Langfassung 29 S. und Kürzungsliste in `review/kap7-entwurf/`). Weitere Kandidaten: 7.7 in 7.2.2 aufgehen lassen, Tabelle Auslegungswerte Armregler, Startmenü knapper.
- [x] **D7 Not-Halt in der Simulation:** Text und Abb. Zustände Ersatzregler beschreiben schon den Zielstand (normaler Not-Halt dämpft nur den Oberkörper, Dämpfen = Voll-Notaus). Bescheid geben, wenn der Code umgebaut ist (Nils, 02.12.). *Code auf BA-Stable b58d319, DB-Angabe nachgezogen (03.12.).*
- [x] **D8 Standardhand am realen Roboter:** im Text schon genannt, Code noch nicht gepusht (Nils, 02.12.). Bescheid geben, dann DB-Angabe nachziehen. *Code auf BA-Stable b58d319, DB-Angabe nachgezogen (03.12.).*
- [x] **D9 Herkunft des Simulators:** Wer hat unitree-mujoco für den G1 angepasst? → Nils 02.12.: unitree_mujoco bringt mehrere Roboter mit, G1 wird ausgewählt und Kleinigkeiten umgestellt. UnitreeMujoco reicht als Quelle, Satz lautet jetzt „eingestellt auf den G1“.

## Kapitel 8 – Evaluation

Entwurf: `Kapitel/08_Evaluation.tex` (25.11., ca. 12 S. mit leeren Ergebnistabellen). Plan und Fragen M1–M9 zum Bearbeiten:
[Claude-Dokument Kap. 8 – Plan und Fragen](https://claude.ai/artifact/39C7DTmREcrEFxtpSCXfR2) (Antwort in die letzte Spalte).
Ohne dich erledigt: V1 (Code-Vergleich, Skript `Daten/kap8/v1_betriebsart.py`) und die Analyse des modularen Aufbaus (8.4.2).

**Messdaten (am wichtigsten)**
- [x] **M1 Stand der Versuche:** je V2, V5, V7, V8, V9, V11 kurz: gemacht ja/nein, Datum, Ordner der Rohdaten. Auf BA-Stable (6a40e47) gibt es noch keine Messmittel und keine Daten (gleich Kap. 5 „Durchführen“, N11).
- [x] **V2 Videodreh** (M5, gleich Kap. 5 N10): Ablauf steht im Text (Nils 09.12.), Bild 3 als fig:videodreh eingebaut. M6 QR-Code entfällt (Video wird nicht fertig, nicht erwähnen).
- [x] **Referenz-PC** (M4): siehe Kap. 5, N4.

**Entscheidungen**
- [x] **M2 Gliederung 8.4** „Aufgabenunabhängigkeit und modularer Aufbau“ ohne Versuch mit externem Projekt. Erledigt: P3/P5 in Kap. 5 freigegeben (25.11.), 8.4.2 weist A7 jetzt über K7.1/K7.2 per Analyse nach.
- [x] **M11 Planer-Messreihe (Tischstudie 26.11.):** Rohdaten, Auswerteskripte und Tabellen „nach_fix“ (Stand nach PR #62) ins Repo, z. B. `Daten/kap8/planer/`, oder sagen, wo sie liegen. Gebraucht für Gesamterfolg, Planungszeit und Abstände in V7 (8.2.3). Der Bericht allein reicht nicht als Datenbasis.
- [x] **M10 Begriff Video:** Nils 09.12.: „Videodreh“, überall umgestellt.
- [x] **M3 V1-Zählung** (60 Stellen in 10 Dateien, 7 Zweckgruppen) als Ergebnis übernehmen?
- [x] **M7–M9:** verfehlte Zielwerte offen benennen, Messreihen in Anhang B, Liste der Limitierungen in 8.5.3.

**Nach dem Umbau vom 08.12. (E1–E6) offen**
- [x] **M4 Referenz-PC:** Prozessor, Speicher, Grafik aus den Messdaten (faps-pc) in Anhang A eingetragen. Offen nur Betriebssystem des PCs und Docker-Version.
- [x] **M11 Planer-Messreihe:** durch die Messreihe `Daten/kap8/headless-2026-12-03/v6_armplaner/` ersetzt.
- [x] **M12 Handgeschwindigkeit K5.1:** erledigt 09.12.: Die 650 mm/s waren ein Auswertefehler (gebündelte Zeitstempel). Aus den gemessenen Gelenkgeschwindigkeiten: 99 % unter 230 mm/s, Spitzen bis 311 mm/s, steht in 7.4.1.
- [x] **M13 Testlauf K5.5:** `test/run_tests.sh sicherheit` am Stand 6d519dc im Container laufen lassen und „x von y bestanden, 0 übersprungen“ melden (in der Cloud fehlen rclpy und PyQt6). Nils 09.12.: macht er am 10.12.
- [x] **M14 Roboter bleibt stehen:** Blieb der G1 bei allen Not-Halt-Auslösungen (07.12.) stehen? Nils 09.12.: alle im Stand ausgelöst, nicht beim Gehen (steht so im Text und in den Limitierungen). Nils 09.12.: blieb immer aufrecht, keine unkontrollierten Schritte, auch bei weit ausgestreckten Armen.
- [x] **M15 Aufgaben kombiniert:** Nils 09.12.: ja, nacheinander (Box heben, Arme halten, gehen, ablegen). Arme im Gehen bewegen bietet kein Bedienweg, kein Bedarf. Im Text 7.2.2 Videodreh und 7.5.1.

**Abhängigkeit:** Kap. 9 (Z-Punkte) übernimmt die Ergebnisse aus 8.1–8.5; V1 ist schon da (Abschnitt 8.1.1).

## Kapitel 9 – Zusammenfassung und Ausblick

Entwurf: `Kapitel/09_Zusammenfassung.tex` (ca. 4 S.), Plan mit Fragen Z1–Z9 als Claude-Dokument
https://claude.ai/artifact/XuFk1M5Ke3kRyD95SYhnTv (Antwort in die letzte Spalte, leer = wie empfohlen).
Kap. 9 wird als letztes fertig: die `\pruefen{}` in 9.1 lösen sich, sobald Kap. 5 und 8 stehen.

**Entscheidungen**
- [x] **Z3 Wortlaut F4:** Modularität als Entwurfsfrage mit Container-Profilen und Andockpunkten als Antwort, ohne Nachweis? Hängt an Kap. 5 (P1–P7).
- [x] **Z7 Ausblick-Themen:** Policy-Transfer, Abgleich mit Realdaten, Navigation mit Wahrnehmung, externes Projekt, Sicherheitsnachweis. Gibt es ein konkretes Folgeprojekt am Lehrstuhl?
- [x] **Z8 Nutzerstudie im Ausblick** (ein Satz: sinnvoll, sobald eine zweite Fassung verglichen werden kann)?
- [x] **Z9 Eigenname der Plattform:** siehe Kap. 6 bzw. Koordinator, Kap. 9 wird danach umbenannt.

**Abhängigkeiten** (kein Material von dir nötig, nur Hinweis)
- [x] Ergebnisse Kap. 8 (V1–V9) und Abgleich A1–A7 in 8.4.1, siehe Kap. 5 „Durchführen“.

## Anhang (Thread „Anhang stimmig aufbauen“, 08.12.2026)

- [x] **AN1 Controller-Grafik:** Platzhalter in Anhang A.5 (`fig:anh_controller`). Vorlage `g1pilot/docs/images/ps4_belegung.svg`, dort ist „Options“ noch mit „Arme übernehmen“ beschriftet, richtig ist „sperren“. → 09.12. gebaut (Variante B je Modus, `Bilder/tikz/controller-belegung.tex`), Belegung aus Code 6d519dc. G1-Doku `11-A-Controller.md` nennt beim Voll-Notaus noch 2 s statt 1,5 s. Geh-Tempo per L2 + Steuerkreuz auf Wunsch Nils entfernt (Grafik, Tabelle A.5 und G1 PR #82). Bitte PR #82 mergen und auf BA-Stable bringen, sonst passt der Anhang nicht zum Bezugsstand.
- [x] **AN2 Bildschirmfotos:** (Startmenü am 10.12. eingebaut, offen nur noch Smartphone) Startmenü, Seite Simulation (A.2, `fig:anh_startmenue`) und Bedienseite auf dem Smartphone (A.6, `fig:anh_smartphone`). Als PNG nach `Bilder/` oder in den Chat.
- [x] **AN3 Testumgebung (Anhang C):** Roboter = G1 EDU mit 29 Freiheitsgraden, Softwarestand nicht angegeben (Nils 10.12.). Hände: keine Angabe, wechseln je Versuch (Nils 10.12.). Versionen in G1 PR #84 festgelegt (Pinocchio Sim/Real gleich 4.1.0), Limitierung „Softwarestände“ gestrichen. 10.12. eingetragen: Ubuntu 22.04.5 LTS, Docker 29.9.3, MuJoCo 3.16.0, Pinocchio 4.1.0 (Sim) / 4.0.0 (Real), Cyclone DDS 0.10.5 mit rmw_cyclonedds_cpp 1.3.4, Python 3.10.12.
- [x] **AN4 Widerspruch Voll-Notaus am Controller:** Kap. 6 (sec:controller) nennt 2\,s Haltezeit, Code 6d519dc hat 1,5\,s für Controller und Bedienoberfläche. Anhang B.2 und A.7 stehen auf 1,5\,s, der Satz in Kap. 6 gehört zum Kapitel-Thread.


## Abbildungen und Tabellen (Thread „Abbildungen und Tabellen bewerten und ergänzen“, 09.12.2026)
Bewertung und Entscheidungen im Doc https://claude.ai/artifact/AiZiWYA38HbP9K535aNEFW.
- [x] AB1 *(10.12. geliefert, `fig:g1_foto`)* Foto des realen G1 EDU für Abschnitt 2.2 (ganzer Roboter mit Beinen und Händen, möglichst ohne Shirt, z. B. am Kran oder stehend). Bisher zeigt der Haupttext den Roboter nur schematisch. Das Videodreh-Foto zeigt nur den Oberkörper.
- [x] AB2 Entwurf neue Abb. 7.2 (gemessener Gelenkwinkelverlauf statt Balken) ansehen und entscheiden: ersetzen oder alte Abb. behalten.
- [x] AB3 Leerraum durch Gleitobjekte (Kap. 3 S. 14, Tab. 5.1 nach Kapitelanfang, Tab. 7.1, Abb. 5.4/5.5) erst in der Schlussrunde beheben (Nils 09.12.).

## Gutachten (Thread „Zwei Gutachten auswerten und einarbeiten“, 09.12.2026)
Entscheidungsvorlage: https://claude.ai/artifact/D6scQssjUAgrw2oGaZR25d (Antwortspalte je Punkt B1–B16, C1–C12, D1–D10).
- [x] B5: Grund für kp 150 / kd 12 in der Sim → aus dem Code-Kommentar übernommen (Realwerte = Unitree-Beispiel unter der Obergrenze 80, MuJoCo braucht höhere Dämpfung), 7.3.2.
- [x] B12: eigener Bahnplaner → 6.4.3 nennt jetzt „eigenes System, kein MoveIt“ mit der Leitidee aus der Doku (Hand darf auf Fläche starten/enden ohne Umweg). G1Pilot als Basis: Nils „gute Grundlage für genau das“, Text in 5.2 bleibt, bis die offenen Kommentare dort geklärt sind.
- [x] B15: Beispielkreuz bei „Korrektur von Grammatik und Rechtschreibung“ gesetzt (`\XBox` statt `\Square`). **Bitte selbst ankreuzen, was wirklich zutrifft**, und das Beispiel ggf. zurücksetzen.
- [x] B16 (10.12. erledigt: Ausgabe von Nils in Anhang C und Limitierung „Softwarestände“ eingetragen): Versionen aus den Images ablesen und in Anhang C bzw. die Limitierung „Softwarestände“ eintragen. Befehl im Ordner `G1/g1pilot` nach `make build`:
  ```bash
  docker run --rm g1pilot-mujoco:v1.0 sh -c "python3 -c 'import mujoco; print(\"MuJoCo\", mujoco.__version__)'; pip3 show cyclonedds | grep -E '^(Name|Version)'"
  for img in g1pilot-sim:v1.1.0 g1pilot-real:v1.2.0; do echo "== $img"; docker run --rm --entrypoint bash $img -c "python3 -c 'import pinocchio; print(\"Pinocchio\", pinocchio.__version__)'; dpkg-query -W ros-humble-rmw-cyclonedds-cpp ros-humble-cyclonedds"; done
  ```
- [x] C7 (Kap. 1): bei deiner Korrektur von Kap. 1 Kurzlabels der F, die zwei Teile von F3 und „kombiniert“ klären (Vermerk als Kommentar vor den Forschungsfragen).
- [x] C11 (5.2): Satz zur Zählweise der Stufen in Tab. 5.2 ergänzt, Regel von mir abgeleitet, bitte bestätigen.
- [x] C12 (5.4–5.6): je einen Halbsatz Rückbezug auf die Zielkonflikte aus 5.1 ergänzen (Vermerke als Kommentar unter den Überschriften).
- [x] E6 (Gutachten 2, 7.2.1): Satz „Am Code-Stand 7fe95c5 werten 63 Stellen in elf Dateien die Betriebsart aus.“ ansehen (du wolltest die Stelle noch prüfen). Gezählt mit `Daten/kap8/v1_betriebsart.py`, davon 1 Stelle im Messwerkzeug `tools/eval/eval_common.py`. Die Zweckgruppen im Folgesatz stammen noch vom Stand c50a8bf.
- [x] E12 (Gutachten 2, A3): A3 verlangt einen „handelsüblichen PC ohne Rechenbeschleuniger“, der Referenz-PC hat Xeon E3-1270 v5 und Quadro K2200. Später prüfen, ob die Simulation die GPU nur für die Anzeige nutzt (dann ein Halbsatz in 7.3.1) oder A3 angepasst werden muss.
- [x] E13 (Gutachten 2, Quelle Inspire2024): Die URL liefert das RH56DFTP-Handbuch, nur der Dateiname heißt RH56E2 (am 10.12. abgerufen, gleiche Datei wie im Quellen-Repo). In Zotero Zugriffsdatum 10.12.2026 und ein Vermerk in *Extra* gesetzt. **Bitte in Overleaf `zotero.bib` → Aktualisieren.**

## PRÜFEN-Marken quer durch die Arbeit (Thread 10.12.)
- [x] 3.4.1 Forschungsausnahme: *bleibt als Aussage stehen, wird nicht weiter aufgegriffen.* Datum Maschinenverordnung: *Satz und Tabelle 3.x nennen kein Datum mehr („gilt erst nach Abschluss dieser Arbeit“).*
- [x] 5.3.1 Dopplung erster/dritter Satz aufgelöst, Alternative „Logik in der Bedienoberfläche“ gestrichen.
- [x] 5.3.3 „Verworfen wurde keine dieser Policies.“
- [x] 5.4.2 Wirkprinzipien im Text erklärt, Zellen je Wirkprinzip in `tab:schutzmechanismen` verbunden; Fernbedienung wirkt (bestätigt).
- [x] 5.5.2 Spalte „Einsatz“ in `tab:bedienwege` nach deinen Angaben, Controller als Hauptbedienweg im Text.
- [x] 5.5.3 Alternativen (Skript, Choregraphe, Lernen aus Demonstrationen) gestrichen.
- [x] 7.5.2 Dokumentation der Andockpunkte: *wird separat geprüft, Marke entfernt.*
- [x] Sicherheitstests 7.4.1/7.6.1/8.1 und Anhang Testumgebung: *Lauf 10.12. (eb11b85 = 7fe95c5 + Dockerfiles), 621/623 bestanden, 2 nur Sim, eingetragen; Protokoll Daten/kap8/sicherheitstests_2026-12-10.txt.*
- [x] N2 Entwurfsgrundsätze: *passt (10.12.), Einleitung so umgestellt, dass die Anforderungen die Gliederung bestimmen.*
