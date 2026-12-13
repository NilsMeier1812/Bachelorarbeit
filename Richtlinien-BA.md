# Richtlinien-BA — Regelwerk für das Schreiben der Bachelorarbeit (FAPS, FAU)

> Zweck: Maschinenlesbare Referenz für Claude-Agents, die an dieser Thesis arbeiten. Vor jeder Text-, Struktur- oder Formatierungsänderung lesen. Dicht, nicht hübsch.

## 0. Meta

### 0.1 Quellen (Kürzel in [eckigen Klammern] hinter jeder Regel)
- **[LF]** Leitfaden für die Erstellung von wissenschaftlichen Arbeiten, FAPS, Stand 2026-02-27 (46 S.). Offizielles Hauptdokument, neuester Stand.
- **[CS]** Cheat Sheet „Erstellung studentischer Arbeiten“, v1.2.0, 2025-01-13, Autoren LG, JW (vermutlich Betreuer-Gruppe). Kompakte Regeln mit Nummern (CS x.y.z).
- **[GS]** Handbuch „GetStarted“ Studentische Arbeiten FAPS, v1.1.1, 2024-04. Organisation, Abgabe, Umfang.
- **[REPO]** Ist-Zustand der LaTeX-Vorlage in diesem Repo (main.tex).
- **[ANNAHME]** Eigene Interpretation/Ergänzung, nicht aus den Dokumenten. Bei Zweifel mit Nils klären.
- **[BA-K]** Gut bewertete FAPS-BA Kalenberg, 2019, „3D-Bahnplanung für autonome Flugroboter“, Maschinenbau, LaTeX, ~74 S. Text. Praxisbeleg, keine Vorgabe.
- **[BA-L]** Gut bewertete FAPS-BA Lauer-Schmaltz, 2018, „GPU-Training / Hyperparameter KNN zur Navigation blinder Jogger“, Mechatronik, Word-Vorlage, ~83 S. Text. Praxisbeleg, keine Vorgabe.
- Auswertung der beiden BAs: §13. Die Arbeiten liegen NICHT im Repo (enthalten personenbezogene Daten); Text daraus nie übernehmen, nur Muster.

### 0.2 Prioritätsregel bei Konflikten
1. Explizite Anweisung von Nils / Betreuer (in Chat oder in dieser Datei unter §12 nachgetragen) > alles.
2. [LF] (neuestes offizielles Dokument) > [CS] > [GS], **außer** in §1 ist ein anderer Default festgelegt.
3. Offene Konflikte stehen in §1. Dort gilt der markierte DEFAULT, bis Nils ihn überschreibt.
4. **Nils' Grundhaltung (2026-10-28):** Die Vorgaben sind ein Rahmen, nicht 100 % bindend; beide Referenz-BAs weichen ab und wurden gut bewertet. → Harte Regeln (§0.3) und Formalia der Vorlage strikt; Stilregeln aus §4 als starke Empfehlung, nicht als Dogma. Lesbarkeit und Logik > mechanische Regelerfüllung. Spielraum-Matrix in §13.1.

### 0.3 Harte Regeln für Agents (nicht verhandelbar)
- **H1 Niemals Quellen erfinden.** Bereits die erste fiktive Quelle = Täuschungsversuch = Note 5,0 [LF 2.2]. Nur Einträge zitieren, die in Zotero (Sammlung „Bachelorarbeit“, in Overleaf als `zotero.bib`) stehen UND von Nils stammen/verifiziert sind. Fehlt ein Beleg: `\qf{<was fehlt>}` setzen (Belegsystem, siehe `CLAUDE.md`; wird rot gedruckt und von `scripts/check.py` gezählt) und Nils Bescheid geben, keinen Bib-Eintrag ausdenken, keine DOI/Seitenzahl raten.
- **H2 Keine Aussage ohne Beleg.** Jede fremde Aussage zitieren [CS 1.7.1, LF 5]; jede eigene Behauptung durch eigene Analyse oder Quelle belegen [LF 2.3].
- **H3 Kein „ich“, „wir“, „man“** im Text [CS 1.4.3, LF 2.3].
- **H4 Vorlage nur im Textteil ändern.** Kopf-/Fußzeilen, Verzeichnisse, Titelseite-Layout nicht manuell anfassen [GS 5.1, LF 4.1]. Persönliche Daten nur über die `\newcommand`s oben in main.tex.
- **H5 Sprache: Deutsch.** Zitierstil DIN ISO 690 (bei englischer Arbeit wäre es IEEE) [GS 5.3.1].
- **H6 Eigene Worte.** Wörtliche Übernahme oder fast wörtliche Übersetzung englischer Quellen gilt als „nicht ausreichend“ [LF 3.3].
- **H7 Main muss kompilieren** (pdfLaTeX + biber), da Overleaf-Sync auf main [REPO].

---

## 1. Konflikte zwischen den Dokumenten + DEFAULT

| ID | Thema | [LF] sagt | [CS] sagt | DEFAULT (bis Klärung) |
|---|---|---|---|---|
| K1 | Tempus | Durchgängig Präsens, ergebnisorientiert. Kein Erlebnisaufsatz in Vergangenheit („Im Rahmen der Arbeit wurde untersucht…“ = schlecht) [LF 2.3] | Zeitlose Erkenntnisse/wiederholbare Ergebnisse: Präsens. Zu bestimmtem Zeitpunkt durchgeführte Tätigkeiten (Experimente): Vergangenheit [CS 1.3] | BESTÄTIGT (Nils, 2026-11-23): Präsens als Grundform überall. Vergangenheit (Präteritum Passiv, „Die Proben wurden … geprüft“) NUR für konkret durchgeführte, einmalige Versuchsdurchführungen in Methodik/Ergebnisse. Nie für Ergebnisse/Erkenntnisse. |
| K2 | Aktiv/Passiv | „Passivsätze sparsam verwenden! Formuliere aktiv!“ [LF 2.3] | „Bevorzugt Passiv“; Aktiv für eigenen Beitrag (Kurzfassung, Schlussfolgerungen) [CS 1.4] | BESTÄTIGT (Nils, 2026-11-23): Aktivsätze mit Sach-Subjekt („Abbildung 4 zeigt…“, „Das Verfahren reduziert…“, „Die Ergebnisse belegen…“). Passiv, wo der Handelnde irrelevant ist (v. a. Methodik). Nie Personen als Subjekt (H3). Erfüllt beide Dokumente. |
| K3 | Gliederung Hauptteil | Einleitung+Zielstellung, Grundlagen/SdT, **Handlungsbedarf**, Methodik, Ergebnisse, Diskussion, Zusammenfassung+Ausblick [LF 3.1] | **Kurzfassung**, Einleitung, Grundlagen, Stand der Forschung (endet mit Forschungsbedarf), Methoden, Ergebnisse, Diskussion, Schlussfolgerungen (Beiträge + Ausblick) [CS 1.1] | Repo-Struktur (§3.1) beibehalten. Handlungsbedarf als letztes Unterkapitel von Kap. 3 (Stand der Technik); eigenes kurzes Kapitel ist laut [BA-L] auch ok. Kurzfassung: keine der beiden Referenz-BAs hat eine → nicht anlegen, außer Betreuer will es. |
| K4 | Mehrfachzitate | Getrennte Klammern `[xy] [yz]`, NICHT `[xy; yz]` [LF 5.1] | Beispiel `[27, 28]` [CS 1.7.3] | [LF]: getrennte Klammern → LaTeX `\cite{a} \cite{b}`. Bestätigt: beide Referenz-BAs nutzen `[2] [3]`. Sammelzitate generell vermeiden [CS 1.7.2]. |
| K5 | Achsbeschriftung Diagramme | DIN 461: Achse mit Pfeil in Anstiegsrichtung, Einheit ersetzt die Zahl am vorletzten Achsenstrich, Rahmen um Diagramm [LF 4.4.2] | „Zeit in s“ [CS 2.4.2] | GEÄNDERT nach Praxisbefund: „Größe in Einheit“ (z. B. „Rechenzeit in ms“) wie [CS] und [BA-K] (gut bewertet, kein DIN 461). DIN 461 nur, wenn Betreuer es ausdrücklich will. Einheitlich über alle Diagramme. |
| K6 | Formel-Nummerierung | Kapitelweise `(X.Y)` [LF 4.4.4] | `(n)` oder `(X.Y)` [CS 2.5.3] | `(X.Y)` — macht scrreprt automatisch. Kein Konflikt in der Praxis. |
| K7 | Verweis auf Formel | – | „Gleichung 1“, Identifier ohne Klammer [CS 2.5.4] | `Gleichung~\ref{eq:x}` (nicht `\eqref`). |
| K8 | „ergibt sich“ | Vermeiden (Reflexivpronomen), stattdessen „resultieren“; keine Sätze „Aus der Betrachtung von xy folgt/ergibt sich…“ [LF 2.4] | Nutzt selbst „ergibt sich zu“ im Formelbeispiel [CS 2.5] | Vermeiden. |
| K9 | Literaturverwaltung | Citavi empfohlen [LF 5.1] | – | GEKLÄRT (Nils, 2026-11-23): Zotero ist in Ordnung. Nils nutzt Zotero online + biblatex/biber (`zotero.bib`). Abgabe verlangt Citavi-Projekt [GS 3.4] → stattdessen Zotero-Export bzw. .bib abgeben; mit Betreuer abklären. |
| K10 | Nummerierung Abb./Tab. | Fortlaufend arabisch (1, 2, 3 …) [LF 4.4.1] | – | Kapitelweise (2.1, 2.2 …), scrreprt-Standard; [BA-K] macht es so, [BA-L] fortlaufend → beides akzeptiert. Nicht umbauen. |

---

## 2. Organisation & Zeitplan [GS 3, LF 7, CS 0]

- Max. Bearbeitungszeit BA (Maschinenbau): **5 Monate**; Abgabe am Lehrstuhl [GS 3.1 Tab. 1]. Studienordnung prüfen.
- Ablauf [GS 3.1]: Kickoff → 2–3 Wochen Einführung/Admin → Anmeldung (einvernehmlich, auch rückwirkend) → **finale Gliederung 4 Wochen nach Anmeldung** → praktische Arbeit + Schreiben → **Vorabgabe Stand der Technik (ggf. weitere Kapitel) bis 8 Wochen vor Abgabe** → Abgabe → Vortrag ±1 Woche um Abgabe → Feedbackgespräch.
- [LF 7]: Spätestens **2 Wochen** nach Start ausführliche Gliederung + relevante Literatur an Betreuer.
- Phasen [CS 0]: Orientierung ~2 Wo (Aufgabenstellung) → Planung ~2 Wo (Arbeitsplan, Methodenwahl, Statistik-Konzept) → Ausführung ~10/14 Wo (iterativ) → Dokumentation ~4 Wo (Bilder, Tabellen, Rohfassung) → Abschluss ~2 Wo (Überarbeitung, Korrektur, Anhang).
- Regeltermine [GS 3.2]: 1–2-wöchentlich, 30 min, 2–3 Folien (Stand + nächste Schritte, Gestaltung egal), in Teams/FAUbox ablegen.
- Arbeitsweise bewertet [GS 2.2]: Selbstständigkeit, Dokumentation (alles nachvollziehbar, Code kommentiert), Ordnung (Ordnerstruktur, aktuelle Dateien).
- Verspätete Abgabe wird nicht bewertet [LF 7]. Merkblatt Prüfungsamt beachten.

### 2.1 Bewertungskriterien schriftliche Arbeit [GS 2.2]
Systematische Vorgehensweise dokumentiert · Einsatz von Methoden/Werkzeugen · Erfüllung der Aufgabenstellung · Anwendung von Fachkenntnissen · Diskussion/kritische Beurteilung der Ergebnisse · Darstellung der Ausgangslage · Selbstständigkeit/eigene Ideen · Sorgfalt, Vollständigkeit, Verständlichkeit · äußere Form · Ausdruck, Stil, Rechtschreibung, Grammatik · Qualität der Quellen + Vollständigkeit der Recherche.

---

## 3. Aufbau der Arbeit

### 3.1 Gesamtstruktur
[LF 3.1]: Deckblatt → Erklärung → Inhaltsverzeichnis → Abbildungsverz. → Tabellenverz. → Formelverz. → Abkürzungsverz. → Hauptteil → Literaturverz. → Anhang → (Lebenslauf).

[REPO] Mapping:
| Datei | Kapitel | Entspricht |
|---|---|---|
| `Kapitel/00_Eigenständigkeitserklärung.tex` | Erklärung | [LF 4.6] |
| `Kapitel/01_Einleitung.tex` | 1 Einleitung | Einleitung und Zielstellung (inkl. Forschungsfragen F1–F4) |
| `Kapitel/02_Humanoide_G1.tex` | 2 Humanoide Roboter und der Unitree G1 | Grundlagen |
| `Kapitel/03_Simulation_Infrastruktur.tex` | 3 Simulation und Software-Infrastruktur | Grundlagen + SdT |
| `Kapitel/04_Faehigkeiten_Verwandte_Arbeiten.tex` | 4 Fähigkeiten humanoider Roboter und verwandte Arbeiten | SdT |
| `Kapitel/05_Handlungsbedarf_Methodik.tex` | 5 Handlungsbedarf, Anforderungen und Bewertungsmethodik | Handlungsbedarf (eigenes Kapitel wie [BA-L]) + Methodik |
| `Kapitel/06_Konzept.tex` | 6 Konzept der Umgebung | Methodik (Konzept) |
| `Kapitel/07_Umsetzung.tex` | 7 Umsetzung | Methodik (Umsetzung) |
| `Kapitel/08_Evaluation.tex` | 8 Evaluation | Ergebnisse + Diskussion (8.5), gegliedert nach F1–F4; seit 2026-11-23 kürzer (keine Nutzerstudie, §12) |
| `Kapitel/09_Zusammenfassung.tex` | 9 Zusammenfassung und Ausblick | Schlussteil |
| `Kapitel/Anhang_*.tex` | Anhang A, B, … | [LF 4.5] |

Gliederung seit 2026-10-30 (mit Nils erarbeitet, Muster [BA-K]): Anforderungen A1–A7 und Forschungsfragen F1–F4 stehen als Kommentare in den Kapiteldateien 01 und 05.

### 3.2 Umfang [GS 5.2, LF 3]
- BA gesamt: **60–80 Seiten inklusive Abbildungen und Tabellen**, gezählt vom ersten Wort der Einleitung bis zum letzten Wort vor dem Literaturverzeichnis; Verzeichnisse, Literaturverzeichnis und Anhang zählen nicht (Betreuerin, 2026-11-23). **Seit 2026-12-10 (Nils): 60–80 ist ein Vorschlag, harte Obergrenze 100 Seiten. Kürzen optional.**
- **Arbeitsregel Nils (2026-11-16, präzisiert 2026-11-17):** (überholt seit 2026-12-10, Obergrenze jetzt 100) Ein Entwurf darf **maßvoll** länger sein als der Endumfang, etwa **Endumfang ÷ 0,6** (Beispiel: 6 Seiten Endfassung → 10–12 Seiten Entwurf); Nils kürzt dann ca. 40 %. **Nicht** ein Vielfaches (ein Entwurf mit 28 statt 10–12 Seiten ist zu lang). Agents halten das Entwurfsbudget ein und markieren Kürzungskandidaten (z. B. `% Kann`-Kommentar über dem Absatz).
- Stand der Technik ≈ **1/3** der Arbeit (bei praktischer Arbeit) [GS].
- Methodik + Ergebnisse + Diskussion ≈ **2/3** der Arbeit [LF 3.7].
- Einleitung: i. d. R. **2 Seiten, max. 3** [LF 3.2].
- Zusammenfassung + Ausblick: **max. 3 Seiten** [LF 3.8].
- Gliederungspunkte sollen ähnliches Gewicht (Inhalt/Umfang) haben [LF 3.1].

### 3.3 Roter Faden [LF 3.1, CS 1.2]
- Beginnt in der Einleitung mit der zentralen Aufgabenstellung; Leser muss jederzeit erkennen, wie ein Teil mit der Aufgabenstellung zusammenhängt. Keine Nebensächlichkeiten.
- Storyline muss allein über die **Topic Sentences** erfassbar sein [CS 1.2.3].
- Storyline muss allein über die **Abbildungen/Tabellen** (inkl. Unterschriften) erfassbar sein [CS 2.1.4].
- Wenn möglich Kernaussage jedes Kapitels in einem Bild zusammenfassen [LF 2.3].
- Argumentation vom Allgemeinen zum Speziellen [LF 4.2].
- Alle Aussagen kausal begründen; Ergebnisse nicht nur auflisten, sondern begründen [LF 3.1].

### 3.4 Kapitel im Detail

**Kurzfassung** (nur falls gefordert, s. K3) [CS 1.1]: Gesamte Arbeit in kurz, alleinstehendes Dokument, Schema „Nature Summary Paragraph“. [ANNAHME: Nature-Schema = 1–2 Sätze Einstieg für breites Publikum → Hintergrund/Fachkontext → konkretes Problem/Lücke → „Hier wird gezeigt…“ Hauptergebnis → Einordnung ggü. bisherigem Wissen → allgemeine Bedeutung/Ausblick. Aktiv erlaubt (CS 1.4.2).]

**1 Einleitung** [LF 3.2, CS 1.1]:
- Schema **Situation → Komplikation → Lösungsansatz** (z. B. 3 Abschnitte) [CS].
- Inhalt [LF]: Hinführung + Relevanz im wissenschaftlichen Kontext; Thema vorstellen + Fragestellung skizzieren; Eingrenzung begründen (Schwerpunkt, was weggelassen wird, warum); ggf. Forschungslage/Lücken; Vorgehen/Methodik kurz; Aufbau der Arbeit.
- Funktion: Orientierung „Was erwartet mich?“. 2–3 Seiten.

**2 Grundlagen** [CS 1.1, LF 3.3]:
- Nur was über das Grundwissen eines Ingenieurs hinausgeht. Kein seitenlanges Lehrbuchwissen, prägnante Übersicht (Tabellen, Übersichtsbilder).
- Zentrale Begriffe definieren und festlegen, wie sie in der Arbeit verwendet werden (z. B. „Digitalisierung heißt hier …“) [LF 2.2, GS 2.1]. Definitionen nur, wenn nicht fachbekannt UND für die Arbeit relevant.

**3 Stand der Technik / Forschung** [LF 3.3, 3.4, CS 1.1, GS 2.1]:
- Überblick über verwandte Arbeiten, **wertungsfrei** dargestellt; nur für die Aufgabenstellung Relevantes; bei mehreren Theorien Überblick.
- Quellen: Zeitschriftenartikel (bevorzugt), Monografien, Konferenzbeiträge, Patente. Auf **Aktualität** achten.
- Systematische Literaturanalyse: Suche → Auswertung → Analyse/Interpretation im Kontext der Forschungsfrage [GS Abb. 1].
- **Handlungsbedarf** (letztes Unterkapitel): Jetzt **Wertung** der Literatur; ungelöste Fragen/Defizite → Forschungslücke → Fragestellung + konkretisierte Zielsetzung der Arbeit herleiten. Erklären: warum dieses Problem, für wen relevant, Beitrag zur Forschung (Theorie, Modell, Methoden, Fakten) + praktische Relevanz; Eingrenzung nach Machbarkeit; was erreicht werden soll, welche Ergebnisse wofür, welche Schlussfolgerungen möglich [LF 3.4].

**4 Methodik** [LF 3.5, CS 1.1]:
- Eigenes Vorgehen, Methoden, alle Arbeitsschritte und Hilfsmittel nachvollziehbar; zuerst Untersuchungsplan (was, wie, wo, wann, durch wen).
- **Reproduzierbarkeit**: andere Forschende müssen die Untersuchung wiederholen können.
- Methodenwahl begründen (warum diese, warum andere nicht; Vor-/Nachteile).
- Gütekriterien: Objektivität, Reliabilität, Validität.
- Stichprobe/Grundgesamtheit so detailliert wie nötig beschreiben + Angemessenheit begründen.
- Auswertungsverfahren nur ausführlich, wenn nicht allgemein üblich.
- Keine iterativen Entwicklungsgeschichten („System 1 hatte Schwächen, daher System 2…“); Zwischenlösungen sind irrelevant [LF 2.3]. Geräteentwicklungen nicht zu detailliert, nur wissenschaftlich relevante/übertragbare Details.

**5 Ergebnisse** [LF 3.6, CS 1.1]:
- **Kapitelbeginn: Kapitel 4 kurz zusammenfassen** („niemandem zuzumuten, Kapitel 4 zu lesen“) [CS].
- Resultate **wertungsfrei**, ohne Interpretation; Struktur orientiert an Theorie und Methodik; mit Grafiken/Tabellen veranschaulichen.

**6 Diskussion** [LF 3.7, CS 1.1]:
- Ergebnisse zusammenfassen, kritisch diskutieren, bzgl. Problem-/Zielstellung interpretieren.
- Wesentliche Beobachtungen/Erkenntnisse (Korrelationen, Kausalitäten).
- **In Stand der Forschung (Kap. 3) einordnen.**
- Bedeutung/Implikationen für Wissenschaft und Praxis.
- **Limitierungen** der Arbeit.

**7 Zusammenfassung und Ausblick / Schlussfolgerungen** [LF 3.8, CS 1.1]:
- An Problem-/Zielstellung der Einleitung anknüpfen; wichtigste Ergebnisse kompakt bzgl. der Fragestellung; in größeren Zusammenhang einordnen.
- Explizit **„Beiträge der Arbeit“** benennen [CS]. Aktiv erlaubt [CS 1.4.2].
- Offene Fragen + warum; Grenzen.
- **Ausblick**: zukünftige Forschung, Verbesserungen, praktische Schlussfolgerungen. Nur hier sind Konjunktiv und subjektive Einschätzungen erlaubt [CS 1.5.2, LF 2.3].
- Max. 3 Seiten.

---

## 4. Sprache & Stil

### 4.1 Grundsätze [LF 2.3]
- Präsens (s. K1), Nominalstil, unpersönlich, keine Füllwörter.
- Erst roten Faden/Argumentation entwerfen, dann formulieren. Jeder Satz muss sitzen, präzise.
- **Indikativ**; kein Konjunktiv (könnte, sollte, müsste, dürfte …), Ausnahme Ausblick [CS 1.5, LF 2.3]. ✗ „das Material könnte eingesetzt werden“ → ✓ „das Material kann eingesetzt werden“.
- Nomenbildung ist wissenschaftlich: ✗ „muss so bearbeitet werden, damit“ → ✓ „Zur bedarfsgerechten Bearbeitung ist auf die Einhaltung von xy zu achten.“

### 4.2 Absätze [CS 1.2, LF 4.3.1, CS 1.8]
- Ein Absatz = **genau ein Argument** (atomar).
- **Topic Sentence** zuerst (enthält das Argument), Folgesätze stützen es.
- **Einstiegssatz (Nils, 2026-11-24, präzisiert 2026-11-30):** Der erste Satz eines Kapitels oder Abschnitts (alle Ebenen) ist ein ganz normaler, guter Satz, der in den Textfluss passt und dabei grob sagt, worum es dort geht, als inhaltliche Aussage. Er ist weder zwangsläufig länger noch irgendwie besonders und muss nicht alles zusammenfassen: Ein guter, lesbarer Satz ist wichtiger als Vollständigkeit, Details folgen in den nächsten Sätzen (§4.7). Muster (6.3): „Derselbe Steuerungscode läuft in der Simulation und am realen G1, weil beide dieselbe Herstellerschnittstelle bedienen.“ Nie als Ankündigung („Im folgenden Kapitel geht es um …“, „In diesem Abschnitt wird … erläutert“). Nie erzwingen: Wo sich kein natürlicher Satz dieser Art anbietet, normal einsteigen.
- Absatz alleinstehend verständlich; jeder Satz baut logisch auf dem vorherigen auf; keine logischen Sprünge zwischen Absätzen.
- **Mind. 2 Sätze** pro Absatz; kein Ein-Satz-Absatz.
- Keine „Wall of Text“.
- Keine Leerzeile zwischen Absätzen innerhalb eines Kapitels [LF 4.3.1]. (LaTeX: normaler Absatz, `\parindent=0` ist gesetzt.)

### 4.3 Verbotsliste / Ersatz [LF 2.3, CS 1.9]
| ✗ Vermeiden | Grund / ✓ Stattdessen |
|---|---|
| ich, wir, man | unpersönlich, Sach-Subjekt |
| Konjunktiv (außer Ausblick) | Indikativ |
| Relative Zeitangaben: kürzlich, später, modern, heute, aktuell, neuerdings | Arbeit wird über Jahre gelesen → absolute Angaben (Jahr) |
| Füllwörter / Verstärker: enorm, sehr, überaus, äußerst | ✗ „Recycling ist enorm bedeutend.“ |
| Implizite Meinung: „jedoch“, „überaus“ wertend; subjektive Einschätzungen | nur im Ausblick. „jedoch“ als neutraler Konnektor ist ok. |
| Unpräzise Adjektive: innovativ, intelligent, modern | konkrete, messbare Eigenschaft |
| Umschreibungen: im Allgemeinen, in der Regel, beispielsweise, teilweise | konkret, vollständig aufzählen |
| Beispiele statt Aufzählung | vollständig + überschneidungsfrei aufzählen (**MECE**), strukturieren, ggf. bewerten |
| Pleonasmen (weißer Schimmel), aufgeblähte Begriffe, erfundene Wörter, übertriebene Steigerungen | – |
| Anglizismen/Fremdwörter, wenn deutscher Begriff existiert | deutscher Fachbegriff |
| Umgangssprache, journalistische Floskeln, Redewendungen | Fachsprache |
| Rhetorische Fragen | klare Aussage |
| Wiederholungen (Wörter und Argumente) | – |
| Schachtelsätze, Substantiv-Ketten, verschachtelte Infinitivkonstruktionen | kurze klare Sätze |
| „ergibt sich“, „Aus der Betrachtung von xy folgt…“ | „resultieren“, s. K8 |
| Betonung von „technischen Herausforderungen“/Anwendungsnähe | wissenschaftliche Qualität, allgemeingültige, übertragbare Erkenntnisse betonen |
| Wörtliche Zitate (häufig) | selten, pointiert; besser Meinungen bewerten und weiterentwickeln |
| Semikolon (;) und Gedankenstrich (— bzw. `---`, auch – als Satzeinschub) im Fließtext | zwei Sätze, Komma oder Doppelpunkt (Nils, 24.11.2026, §12). Bis-Strich in Bereichen (3–5 S., 6.2–6.5) bleibt |

### 4.4 Begriffe & Abkürzungen [CS 1.6, 1.9.3, LF 2.3]
- Fachbegriffe **konsistent** in Wahl und Schreibweise (✗ „3D-Druck“/„3D Druck“/„3-D-Druck“; immer „CAD-Modell“). Kein Ersatz durch unpassende Synonyme.
- Abkürzungen beim **ersten Auftreten einführen** („Liquid Additive Manufacturing (LAM)“), danach konsequent nutzen; keine unnötigen/unüblichen Abkürzungen; [LF]: nur wenn nötig. Alle ins Abkürzungsverzeichnis.
- LaTeX: `\acro{LAM}{Liquid Additive Manufacturing}` in main.tex, im Text `\ac{LAM}` (erste Nutzung automatisch ausgeschrieben).

### 4.5 Zahlen, Einheiten, Leerzeichen [LF 2.3, 4.3.3, CS 1.9]
- Zahlen **null bis zwölf ausschreiben**, ab 13 Ziffern [LF]. [ANNAHME: gilt nicht bei Wert+Einheit, Formeln, Tabellen, Versuchsnummern → dort Ziffern.]
- Einheiten nicht kursiv [CS 1.9.2].
- Geschütztes (schmales) Leerzeichen zwischen Wert und Einheit [CS: LaTeX `\,`]: `44\,mm`.
- Geschütztes Leerzeichen außerdem [LF 4.3.3]: Titel + Name (`Prof.~Dr.~X`), Datum (`19.~September~2007`), Abkürzungen (`z.\,B.`, `u.\,a.`, `d.\,h.`, `z.\,T.`), Zahlen mit Bezug (`Nr.~5`, `1.350~Personen`), Verweise (`Abbildung~\ref{}`, `Tabelle~\ref{}`, `Kapitel~\ref{}`).
- Nie doppelte Leerzeichen (LaTeX unkritisch).
- Tausenderpunkt im Deutschen: `1.350`; Dezimalkomma. [ANNAHME: in Mathe `{,}` verwenden: `$1{,}5$`.]

### 4.6 Konnektoren & Formulierungshilfen [LF 2.4, Tab. 1]
- Folge: sodass, deshalb, daher, folglich, somit, demnach, aus diesem Grund.
- Gegensatz: während, dagegen, im Gegensatz zu, vielmehr, im Vergleich zu.
- Ursache: weil, da, aufgrund, infolge, wegen.
- Einschränkung: obwohl, trotzdem, dennoch, zwar – aber, allerdings, jedoch.
- Erläuterung: nämlich, das heißt.
- Zeit: anschließend, im Anschluss daran, nachfolgend, im Folgenden, zuvor, schließlich.
- Aufzählung: sowie, außerdem, darüber hinaus, nicht zuletzt, zum einen – zum anderen, einerseits – andererseits.
- Betonung: insbesondere, vor allem, besonders.
- Bedingung: wenn, falls, sofern. Beispiel: z. B., u. a., exemplarisch.
- Verweis auf Darstellungen (variieren!): „In Abbildung X ist … dargestellt.“, „Tabelle X verdeutlicht/skizziert/bildet … ab/stellt den Zusammenhang zwischen … und … her.“, „Gemäß Abbildung X wird der Wirkzusammenhang von … ersichtlich.“, „Durch Gegenüberstellung von X und Y resultieren folgende Schlussfolgerungen …“.


### 4.7 Satzbau und Lesbarkeit (Nils, 30.11.2026)
Die Arbeit ist komplex, längere Sätze sind deshalb normal. Jeder Satz muss aber beim ersten Lesen verständlich sein.
Im Zweifel zwei Sätze statt eines Schachtelsatzes, und lieber eine Information weniger als ein unlesbarer Satz.
Grundlage sind Schreibratgeber von Hochschulen (abgerufen 30.11.2026, nur als Stilhilfe, keine Quellen der Arbeit):
Schreibzentrum Jena (Braun: „So verbessern Sie Ihren Stil“), Schreibwerkstatt Mainz („Wissenschaftlich formulieren“),
Schreibberatung VWL Mannheim („Präzise formulieren“), Uni Wien (Brandt, Hamburger Verständlichkeitsmodell),
KTH Stockholm und Google Technical Writing.
- **Ein Gedanke pro Satz.** Was ein neues Argument aufmacht, bekommt einen eigenen Satz (Jena, Google).
- **Die Hauptsache gehört in den Hauptsatz,** nicht in einen Nebensatz (Mainz, Mannheim, Wien).
- **Höchstens ein Nebensatz vor dem Hauptsatz** (Mainz). ✗ „Weil …, das …, läuft …“
- **Subjekt und Verb nah beieinander,** keine langen Einschübe mitten im Hauptsatz (Mannheim). ✗ „Der Regler, der …,
  weil …, sendet …“ → ✓ „Der Regler sendet … Er …, weil …“
- **Satzlänge variieren:** kurze und mittellange Sätze abwechseln (Mainz). Ab etwa 20 Wörtern gilt ein Satz nicht mehr als
  leicht verständlich (Jena), ab etwa drei Zeilen ist er meist ein Schachtelsatz (Mannheim). Für diese Arbeit gilt:
  über 35 Wörter, drei Nebensätze oder zwei Nebensätze in mehr als 28 Wörtern nur, wenn sich der Satz nicht sinnvoll
  teilen lässt.
- **Aufzählungen mit eigenem Satzbau** (mehrere Teilsätze nach Doppelpunkt) lieber als eigene Sätze oder Liste schreiben (Google).
- **Nominalstil maßvoll** (§4.1): keine Ketten aus -ung/-heit/-keit, Genitivketten oder Funktionsverbgefügen (Jena, Mainz, Mannheim).
- **Erster Satz eines Kapitels oder Abschnitts** (§4.2): ein normaler, gut lesbarer Satz, nicht länger oder voller als
  die übrigen. Anhaltspunkt: höchstens etwa 25 Wörter, höchstens ein Nebensatz, kein Einschub. Er nennt grob den Kern,
  Details folgen in den nächsten Sätzen.
- Beim Teilen eines Satzes wandern `\cite{}\ev{}` mit der Aussage mit. Die Paraphrase darf dabei nicht mehr behaupten als der Beleg.
- **Mechanisch:** `scripts/stil.py` meldet `schachtelsatz` und `erster-satz` (Schwellen oben). Die Funde sind Hinweise,
  ob und wie umformuliert wird, entscheidet das Modell bzw. Nils.

---

## 5. Formalia & Layout [LF 4, CS 1.8, 3, GS 5.1]

- A4, Arial 12 pt, Zeilenabstand 1,2, **Blocksatz mit Silbentrennung** [LF 4.1, CS 1.8.1]. [REPO: erledigt via scrreprt 12pt, helvet, setstretch 1.2]
- Silbentrennung prüfen (Fehler wie „Maschine-nbau“) [LF 4.3.2]. LaTeX: bei Bedarf `\hyphenation{...}` oder `"-`.
- Keine **Schusterjungen/Hurenkinder** [CS 1.8.2]. [ANNAHME LaTeX: `\widowpenalty=10000 \clubpenalty=10000` bzw. am Ende manuell prüfen.]
- Hervorhebungen nur im Ausnahmefall; nicht unterstreichen [LF 4.1].
- **Code-Schrift (Nils, 10.12.2026):** `\texttt{}` nur für Zeichenketten, die genau so eingetippt werden oder so im Code stehen: Befehle, Datei- und Pfadnamen, Topics, Felder und Konfigurationsschlüssel, MJCF-Elemente, Netzwerkschnittstellen (`lo`), Branch, Commit-Hash, URL/Endpunkt, Testgruppen. **Namen** von Paketen, Repositories, Schnittstellen und Nachrichtentypen in normaler Schrift (unitree\_mujoco, unitree\_sdk2, arm\_sdk, rmw\_cyclonedds\_cpp, LowCmd, LocoClient, Repository G1). Kein eigenes Makro.
- Aufzählungszeichen: **quadratisch, FAPS-Grün**, keine runden [LF 4.1]. [REPO: per enumitem gesetzt; Ebene 2 aktuell „–“.]
- FAPS-Grün = **RGB 151, 193, 57** [LF Abb. 4]. [REPO: `FAPSGruen`]

### 5.1 Gliederung / Inhaltsverzeichnis [LF 4.2, CS 3]
- Max. **3 numerische Ebenen** (1, 1.1, 1.1.1); kein `\paragraph` nummeriert. Nach letzter Ziffer kein Punkt.
- **Wer A sagt, muss B sagen**: gibt es 1.1, muss es 1.2 geben (alle Ebenen).
- Hauptkapitel mit **mind. 3 Unterkapiteln** [LF]; ideal gleichmäßig (z. B. 5×4×3).
- Zu jeder Überschrift gehört Text; jedes Hauptkapitel beginnt mit kurzer Einleitung **vor** dem ersten Unterkapitel [LF 3.1].
- Überschriften aussagekräftig, konsistent, im Verzeichnis wörtlich gleich wie im Text.
- Ästhetischer Umbruch langer Überschriften: `\section[Kurzform fürs TOC]{Lange Überschrift}` [CS 3.2].
- Seitenzahlen: Verzeichnisse römisch (Deckblatt nicht gezählt), arabisch ab Einleitung [LF 4.2]. [REPO: erledigt]

### 5.2 Anhang [LF 4.5]
- Technische Zeichnungen, große Tabellen/Diagramme, ergänzende Dokumente. Jeder Anhang auf neuer Seite, Großbuchstaben: „Anhang A – Name des Anhangs“.
- Bedienanleitung (README des G1-Repos): **nur die relevanten Teile** in den Anhang, nicht die ganze README (Betreuerin, 2026-11-23). Der Haupttext ist keine Anleitung; für Bedienschritte auf den Anhang verweisen.
- Abbildungen im Anhang: „Anhang A – Abbildung 1“ usw., NICHT im Abbildungsverzeichnis [LF 4.4.1]. [ANNAHME/TODO LaTeX: im Anhang Zähler/Caption-Präfix umstellen und `\caption[]{}`-Einträge aus LOF ausschließen, z. B. `\captionsetup{list=no}`; Vorlage prüfen.]

### 5.3 Eidesstattliche Erklärung [LF 4.6, GS 3.4]
Gesondertes Blatt **ohne Seitennummer nach dem Deckblatt**, eigenhändig unterschrieben. Mustertext [LF]:
> Ich versichere, dass ich die Arbeit ohne fremde Hilfe und ohne Benutzung anderer als der angegebenen Quellen angefertigt habe und dass die Arbeit in gleicher oder ähnlicher Form noch keiner anderen Prüfungsbehörde vorgelegen hat und von dieser als Teil einer Prüfungsleistung angenommen wurde. Alle Ausführungen, die wörtlich oder sinngemäß übernommen wurden, sind als solche gekennzeichnet.
> Erlangen, den XX.XX.20XX — Vorname Nachname

(Einzige Stelle mit „ich“, da Formtext.)

---

## 6. Darstellungsobjekte (Abbildungen, Diagramme, Tabellen, Formeln)

### 6.1 Allgemein [LF 4.4, CS 2.1]
- Jedes Objekt **im Text referenziert**; nach der ersten Erwähnung und möglichst nah am Bezugstext platzieren (LaTeX: `[htbp]`, Referenz vor dem Float).
- **Objekt vor dem erläuternden Text (Nils, 01.12.2026):** Im PDF darf keine Abbildung oder Tabelle hinter den Text rutschen, der sie erklärt. Deshalb steht direkt nach jedem `\end{figure}` bzw. `\end{table}` ein `\FloatBarrier` (Paket placeins, in main.tex geladen). Das Objekt erscheint so an seiner Stelle oder oben auf der nächsten Seite. Dafür entsteht manchmal Weißraum am Seitenende, den Nils in Kauf nimmt. `scripts/stil.py` meldet fehlende `\FloatBarrier` (Regel `floatbarrier`), `python3 scripts/abbildungen.py --reihenfolge` prüft nach dem Bauen im PDF, dass jedes Objekt nach seinem ersten Verweis und höchstens eine Seite später steht.
- Objekt + Unter-/Überschrift **alleinstehend verständlich**.
- Schrift in Objekten = Fließtext (Arial/Helvetica, Deutsch); Größe ~10 pt ok, aber **einheitlich** über alle Objekte.
- Objekte **zentriert**, Beschriftung **linksbündig** [LF]. [REPO: caption raggedright, small, italic]
- Einheitliches Farbschema, FAPS-Farben empfohlen; Flächen nur füllen, wenn Farbe Bedeutung trägt [LF 4.4.1].
- Platzbedarf vs. Inhalt kritisch prüfen; Größe sinnvoll [LF 4.4, CS 2.2.5].
- Fremde Bilder/Tabellen/Formeln: Quelle ins Literaturverzeichnis + `[n]` an Caption. Nachgebaut/vereinfacht/modifiziert: „in Anlehnung an [n]“ [LF 4.4.1].

### 6.2 Abbildungen [LF 4.4.1, CS 2.2, GS 5.4]
- **Unterschrift** (unter dem Bild), fortlaufend arabisch nummeriert, ins Abbildungsverzeichnis.
- Caption-Aufbau [CS]: **Titel im Nominalstil**, danach Zusatzinfos in ganzen Sätzen mit Satzzeichen. LaTeX: `\caption[Titel]{Titel. Erläuternder Satz.}` (Kurzform fürs Verzeichnis).
- **Hochaufgelöst**: bei 300 % Zoom im PDF keine Pixel → Vektor (PDF/SVG→PDF) bevorzugt [CS 2.2.4].
- Breite = Textbreite **16 cm** als Referenz [LF, GS]. [REPO: Textbreite 21−3−2 = 16 cm → `width=\textwidth`]
- Keine Rahmen um Abbildungen [LF].
- Eigene Grafiken > kopierte; einfache Grafiken aus Papern nachbauen, komplexe dürfen (mit Zitat) übernommen/erweitert werden [GS 5.4].
- Fotos vollständig beschriften (Komponenten, Bereiche, Grenzen); Komponenten, Achsen, Parameter vollständig bezeichnen; Legenden vollständig (insb. Prozessparameter) [LF].
- Objekt-Abbildungen (Fotos, Mikroskopie, CAD) brauchen **Maßstab** [CS 2.2.6].
- Abstand 12 pt vor Abbildung [LF] (in LaTeX via Float-Abstände, nicht manuell).
- **Titelbild** [LF 4.4.1, CS 2.6]: ansprechend, vermittelt eine Botschaft; keine Beschriftung/Nummer, nicht im Verzeichnis; Quellen ggf. unten auf der Folgeseite. [REPO: `\Titelbild` in main.tex]

### 6.3 Diagramme [LF 4.4.2, CS 2.4]
- Diagrammtyp sinnvoll wählen [CS 2.4.1].
- Nach **DIN 461**: Achsen beschriftet, Pfeil in Anstiegsrichtung (nicht bei Versuchsnummern o. Ä.), Einheit ersetzt die Zahl am **vorletzten** Achsenstrich, alle relevanten Infos im Diagramm, **Rahmen um Diagramm**. Schrift nicht zu klein, Arial. (s. K5)
- Diagramme werden als **Abbildung** beschriftet (kein eigener Typ).

### 6.4 Tabellen [LF 4.4.3, CS 2.3]
- **Überschrift** (über der Tabelle), Titel im Nominalstil + Zusatzsätze [CS]; arabisch nummeriert; Tabellenverzeichnis. [REPO: `captions=tableheading`]
- Referenz im Text **vor** der Tabelle.
- Inhalt linksbündig oder zentriert, **kein Blocksatz**; Schriftgröße einheitlich (oft 10 pt).
- Seitenumbruch nie innerhalb einer Zeile; bei Fortsetzung Tabellenkopf wiederholen (LaTeX: `longtable`/`xltabular` mit `\endhead`).
- Umfangreiche Tabellen in den Anhang.
- Stil: FAPS-Stil (grüner Kopf) oder schlicht [LF Tab. 2/3]. [REPO: booktabs vorhanden]

### 6.5 Formeln [LF 4.4.4, CS 2.5]
- In den Satz eingebunden, inkl. Satzzeichen nach der Formel („…ergibt sich zu $y=mx+t,$ wobei …“).
- Nummer rechtsbündig in runden Klammern, kapitelweise `(X.Y)`.
- Variablen unter der Formel erklären ([LF]: tabellarisch „mit: F: Kraft, m: Masse …“; [CS]: „wobei m die Steigung … symbolisiert“).
- Verweis: „Gleichung~\ref{eq:…}“ (s. K7).
- Formelverzeichnis: [REPO] `\formeleintrag{Beschreibung}` direkt nach der Gleichung; Schalter `\MitFormelverzeichnistrue` in main.tex.

### 6.6 Layout eigener Grafiken: Abstände, Ausrichtung, Überlappung (Nils, 02.12.2026)
Gilt für alle TikZ-Grafiken mit den Stilen aus `ba-grafik.tex`. Gemessen wird im 12-pt-Arbeits-PDF, nicht in einer
Einzelvorschau. Prüfwerkzeug: `python3 scripts/grafikcheck.py --kapitel N` (nach `scripts/build.py`), es markiert
die Funde nummeriert in einem Bild je Abbildung. Die Werte in Klammern sind die Schwellen des Skripts.

**Fehler (vor „fertig“ immer beheben):**
- Kein Text überlappt einen anderen Text.
- Kein Text ragt über einen Kastenrand oder liegt auf einer Rahmenlinie. Beschriftungen an Pfeilen, die eine
  Rahmenlinie kreuzen, so setzen, dass sie ganz innen oder ganz außen stehen.
- Kästen überlappen sich nicht teilweise (ganz enthalten ist erlaubt, z. B. Kasten im Rahmen).
- Keine Linie und kein Pfeil läuft durch einen Text (auch nicht durch einzelne Buchstaben, auch nicht der Trennstrich
  zwischen Teilbildern). Linien hinter einem gefüllten Kasten zählen nicht.

**Raster (Warnungen, jede am Bild prüfen und begründet beheben oder bewusst lassen):**
- **Gemeinsame Grundlinie (Nils, 13.12.2026):** Wörter, die zusammengehören, aber als getrennte Knoten stehen (z. B.
  links und rechts eines Pfeils, „letztes | Gelenkziel“), stehen immer auf derselben Grundlinie. In TikZ mit
  `anchor=base east`/`base west` am selben Punkt setzen (z. B. `at ([yshift=-0.7ex]x,y)`), nie mit `anchor=east`/`west`,
  weil die Mitte von Ober- und Unterlängen abhängt. Keine Rechnung wie `y-0.7ex` in der Koordinate (die Zahl wird dann pt).
- **Innenabstand:** Text hält zum eigenen Kastenrand mindestens 2 pt (der Stil `ba block` hat `inner sep` 3 pt).
- **Zentrierung im Kasten:** Text steht senkrecht mittig (oben und unten höchstens 2 pt verschieden), bei zentriertem
  Text auch waagerecht. Linksbündiger mehrzeiliger Text ist erlaubt, wenn alle Zeilen bündig beginnen.
- **Titel eines Rahmens** (`ba gruppe`, Prozessrahmen): steht mittig in seinem eigenen Streifen, also zwischen
  Rahmenkante und Inhalt mit gleichem Abstand oben und unten (höchstens 2 pt verschieden). Ein Titel unten steht
  entsprechend mittig zwischen Inhalt und Unterkante. Beispiel Abb. 7.8 vor der Korrektur: „IK-Prozess“ 1,1 pt unter der
  Oberkante, aber 9,3 pt über dem Inhalt.
- **Innenabstand eines Rahmens:** links und rechts gleich, oben und unten gleich, jeweils ohne den Titelstreifen
  (höchstens 3 pt verschieden). Kein Rahmen mit viel Leerraum auf einer Seite.
- **Gleiche Größen:** Kästen nebeneinander in einer Reihe sind gleich hoch, Kästen übereinander in einer Spalte gleich
  breit (höchstens 1 pt verschieden). Positivbeispiel Abb. 7.8: alle Kästen einer Reihe gleich groß. Kleine
  Höhenunterschiede kommen oft von Unterlängen, dann `text depth`/`minimum height` setzen.
- **Gleiche Abstände:** Zwischenräume einer Reihe oder Spalte sind gleich (höchstens 2,5 pt verschieden).
- **Bündige Kanten:** Kanten, die übereinanderliegen sollen, sind genau bündig. Ein Versatz zwischen 1 und 4 pt wirkt
  wie ein Fehler: entweder bündig oder deutlich versetzt.
- **Nachbarn auf einer Höhe (Nils, 10.12.2026):** Zwei etwa gleich hohe Kästen direkt nebeneinander haben dieselbe
  Ober- und Unterkante oder zumindest dieselbe Mitte. `grafikcheck.py` warnt sonst („nicht auf gleicher Höhe“).
- **Luft:** Text klebt nicht an fremden Kästen (mindestens 1,5 pt Abstand).
- **Trenner mittig (Nils, 07.12.2026):** Ein Trenner zwischen Teilbildern (`ba trenner`) hat zur nächsten Kante bzw.
  zum nächsten Inhalt links und rechts (oben und unten) denselben Abstand (höchstens 1 pt verschieden). Anlass: Abb.
  „Verteilung der Prozesse“, Trenner 0,3 cm aus der Mitte.

Kurze Formelzeichen an Geometrie (z. B. $P$, $C$) meldet das Skript nur als Warnung. Fotos und eingebundene
Rastergrafiken werden nicht vermessen. Das Skript ersetzt das Ansehen nicht: Gewollte Abweichungen (z. B. absichtlich
versetzte Ebenen) bleiben, wenn sie beim Ansehen begründet sind.

---

## 7. Zitieren & Literatur [LF 5, CS 1.7, GS 5.3]

### 7.1 Stil
- **DIN ISO 690, numerisch**: `[n]` im Text, keine Seitenangabe nötig [LF 5.1]. [REPO: biblatex `style=iso-numeric`]
- Mehrere Quellen: getrennte Klammern `[1] [2]` (s. K4). Sammelzitationen am Absatzende vermeiden [CS 1.7.2].
- Literaturverzeichnis: nur tatsächlich zitierte Werke, **in Zitierreihenfolge** nummeriert, keine Untergliederung nach Quellentyp, hängender Einzug (Sondereinzug) [LF 5.1]. [REPO/ANNAHME: biblatex-iso690 sortiert standardmäßig nach Zitierreihenfolge; prüfen]

### 7.2 Platzierung [CS 1.7.1, LF 5.2.3]
- Beleg für **einen Satz**: am Satzende **vor** dem Punkt: `… Seilroboter~\cite{x}.`
- Beleg für **ganzen Absatz** (nur diese eine Quelle): am Absatzende **nach** dem Punkt: `… Satz. \cite{x}`
- **Projektregel (Betreuerin, 08.12.2026):** Vor dem Punkt = Satzquelle, hinter dem Punkt = Absatzquelle.
  Hat ein Absatz nur eine einzige Quelle, steht sie einmal hinter dem letzten Punkt. Haben zwei oder mehr direkt
  aufeinanderfolgende Sätze dieselbe Quelle, reicht der Vermerk beim letzten davon. Ziel: das PDF sieht ruhig aus.
- **Umsetzung im LaTeX:** Intern behält jeder Satz seinen Beleg (besser prüfbar). Im PDF unsichtbare Satzbelege heißen
  `\icite{x}\ev{x.NN}`, die Absatzquelle `\acite{x}`. Nicht von Hand verteilen: `python3 scripts/zitierweise.py --fix`
  setzt die Form, `check.py` meldet Fehler (unsichtbarer Beleg ohne sichtbaren Vermerk) und Zusammenfassbares (Warnung).
  Konservativ: Ein Satz ohne Zitat unterbricht eine Folge, ein Absatz mit unbelegtem Satz bekommt keine Absatzquelle,
  Zitate mitten im Satz, mit Seitenangabe und in Listen, Tabellen, Captions und Absätzen mit Formeln bleiben sichtbar.

### 7.3 Zitatarten [LF 5.2.2–5.2.4]
- **Direkt**: buchstaben-/zeichengetreu, in Anführungszeichen (LaTeX `\enquote{}`), Quelle direkt danach; fremdsprachig im Original lassen; eigene Einfügungen `[ ]`, Auslassungen `[…]`, Fehler `[sic!]`, eigene Hervorhebung `[Hervorhebung durch verfassende Person]`; > 3 Zeilen: eingerückter Block, kursiv, ohne Anführungszeichen. Selten verwenden.
- **Indirekt** (Standardfall): sinngemäß, eigene Worte, ohne Anführungszeichen, mit `[n]`. Auch umformulierte/zusammengefasste Inhalte brauchen die Quelle.
- **Sekundärzitat**: möglichst Original zitieren; sonst Sekundärliteratur im Verzeichnis nachweisen.
- Übernommene Bilder/Tabellen/Formeln ebenfalls zitieren (§6.1).

### 7.4 Quellenqualität [LF 3.3, 5.3–5.5]
Kriterien: **zitierfähig** (öffentlich auffindbar; graue Literatur wie BA/MA, Skripte, Firmeninterna nur eingeschränkt), **zitierwürdig** (wissenschaftliche Fragestellung, klare Struktur, präzise Terminologie, Text-Text-Bezüge, angemessene Methodik, theoretische Fundierung), **relevant** (konkreter Bezug; aktuelle Quellen aus renommierten Journals > ältere/journalistische).

| Rangfolge | Quellentyp |
|---|---|
| ✓✓ | Fachzeitschriften/E-Journals (peer-reviewed), Konferenzbeiträge, Dissertationen, Patente, Normen, amtliche Veröffentlichungen |
| ✓ | Fachbücher/Monografien, Sammelwerk-Beiträge (einzeln), Fachlexika (für Definitionen) |
| ~ | Lehrbücher (Einstieg/Grundlagen), Arbeitspapiere/Forschungsberichte (Qualität prüfen), Unternehmens-/Marktstudien (Interessen prüfen) |
| ✗ (nur wenn selbst Untersuchungsgegenstand / keine Alternative) | Internetquellen ohne Qualitätssicherung, Zeitungen (nur aktuelle Meldungen), Social Media, Blogs, Wikipedia, Schülerduden/Brockhaus, hausarbeiten.de, GRIN |

- Internetquellen nur, wenn keine aktuelle Literatur in anderen Medien (z. B. Softwareentwicklung); Seriosität prüfen.
- **Projektregel (Betreuerin, 2026-11-23):** GitHub-Repos und offizielle Websites (z. B. Unitree-Support) sind ausdrücklich erlaubt, **immer mit Abrufdatum**, bei GitHub zusätzlich mit **Commit-Hash** des zitierten Stands. Blogs, Foren, Wikipedia bleiben ✗. Umsetzung in Zotero und im Belegsystem: `CLAUDE.md`, „Websites und GitHub-Repos als Quelle“.
- Elektronische Quelle beantwortet **Wer? Was? Wo? Wann?**: kein Autor → Herausgeber/Organisation, sonst „o. V.“; ohne Titel → Beschreibung in `[ ]`; Medium in `[ ]` ([Podcast], [Film]); DOI bevorzugt, sonst vollständige URL + Abrufdatum (URL nie mit Bindestrich trennen); unsicheres Datum → „o. J.“/„o. D.“. Schema: `Nachname, Vorname (Jahr): Titel. [Angaben]. DOI oder online unter: URL (Abrufdatum).` Kein Punkt nach DOI.
- biblatex-Felder dafür: `doi`, `url`, `urldate`, `howpublished`, `organization`.

### 7.5 Recherche-Tipps [GS 5.3.2]
Dimensions, FAU-Katalog (VPN), Google Scholar (+ Alerts), Scopus, Web of Science; Patente: DEPATISnet, Google Patents. Surveys/Reviews für Überblick; Literaturverzeichnisse passender Paper durchgehen (Schneeball); Publikationen von Autoren/Instituten durchsuchen; Unzugängliches über Betreuer/UB beschaffen.

---

## 8. Schreibprozess [LF 2.1]
- Phasen: Orientierung/Planung → Auswertung/Datenerhebung/Gliederung → Rohfassung → Überarbeitung → Korrektur/Layout. Lesen und Schreiben laufen parallel.
- Erste Fassung = Rohfassung; mehrere Überarbeitungsrunden einplanen, jeweils mit Fokus auf: (1) Zielgruppe/Zweck, (2) Aufbau/Gliederung, (3) Inhalt (Lücken, Wiederholungen, Logik, Argumentation), (4) Sprache/Stil.
- Lesen mit Leseziel; aktiv lesen, Kerngedanken in eigenen Worten festhalten.

---

## 9. Abgabe [GS 3.4, LF 7]
- **1 gebundenes Exemplar**, doppelseitig (sofern nicht anders abgesprochen), **klebegebunden, klare Deckfolie, grünes Abschlussblatt (FAPS-Grün)**; persönlich beim Betreuer mit Datenträger.
- Zusätzlich elektronisch (PDF) + Abgabeordner in Teams/FAUbox, identisch mit Datenträger (CD/USB/SD), eindeutig benannte Dateien:
  - Arbeit digital (LaTeX-Quellen + PDF)
  - Literaturverwaltung (Citavi-Projekt; hier: Zotero-Bibliothek bzw. `zotero.bib` + PDFs, s. K9)
  - Grafiken als Nativdaten + Austauschformat
  - Alle Arbeitsdateien dokumentiert/aufbereitet: Code (kommentiert), CAD, Messdaten
  - Dokumentation: Fotos, Videos, Code-Anleitungen
- Checkliste: Erklärung enthalten **und unterschrieben**? Datenträger dabei? **Korrektes Abgabedatum auf dem Titelblatt**?

## 10. Abschlussvortrag [GS 6]
- Pflicht bei BA. **20 min Vortrag + 10 min Fragen**. Aufbau **S-C-R** (Situation – Complication – Resolution). FAPS-PowerPoint-Vorlage. Ergebnisse (auch Literatur) möglichst visualisieren. Termin ±1 Woche um die Abgabe.

---

## 11. Prüfliste für Agents

### 11.1 Pro geschriebenem Absatz/Abschnitt
- [ ] Topic Sentence vorn, ein Argument, ≥ 2 Sätze, logisch an Vorabsatz angeschlossen
- [ ] Kein ich/wir/man; kein Konjunktiv (außer Ausblick); Tempus nach K1
- [ ] Keine Füllwörter, relativen Zeitangaben, vagen Adjektive, Floskeln, rhetorischen Fragen (§4.3)
- [ ] Keine Schachtelsätze, erster Satz im Abschnitt einfach (§4.7)
- [ ] Jede fremde Aussage mit `\cite{}` an richtiger Position (§7.2); nur existierende Bib-Einträge (H1)
- [ ] Begriffe/Schreibweisen konsistent; Abkürzungen via `\ac{}` und im Verzeichnis
- [ ] Zahlen ≤ 12 ausgeschrieben (außer mit Einheit); `\,` zwischen Wert und Einheit; `z.\,B.` usw.
- [ ] Inhalt passt zur Rolle des Kapitels (SdT wertungsfrei, Ergebnisse ohne Interpretation, Wertung erst in Handlungsbedarf/Diskussion)

### 11.2 Pro Abbildung/Tabelle/Formel
- [ ] Im Text referenziert (`Abbildung~\ref{}`), vor/nahe dem Objekt
- [ ] Caption: Nominalstil-Titel + erläuternde Sätze; Abb. unten, Tab. oben; alleinstehend verständlich
- [ ] Quelle `[n]` bzw. „in Anlehnung an [n]“ bei Fremdinhalten
- [ ] Vektor/hochaufgelöst, Schrift einheitlich, Achsen nach DIN 461, Maßstab bei Objektfotos, Legende vollständig
- [ ] Formel im Satz mit Satzzeichen, Variablen erklärt, `\formeleintrag{}`
- [ ] Eigene Grafik: `scripts/grafikcheck.py` zeigt 0 Fehler, Warnungen am markierten Bild geprüft (§6.6)

### 11.3 Vor Abgabe (Fragenkatalog [LF 6] + formale Checks)
- [ ] Zentrale Fragestellung in der Einleitung klar herausgearbeitet?
- [ ] Bedeutsame Literatur mit sinnvoller Schwerpunktsetzung besprochen (nicht maximal viel)?
- [ ] Herleitung Soll aus Ist nachvollziehbar; Ergebnisse umsetzungsfähig?
- [ ] Einordnung in bisherige Literatur erfolgt?
- [ ] Ausblick mit konkreten Ansätzen?
- [ ] Tabellen/Abbildungen klar? Storyline über Topic Sentences und über Abbildungen allein erfassbar?
- [ ] Knappe, vollständige Zusammenfassung vorhanden?
- [ ] Umfang ausreichend aber knapp (≈ 60–80 S.)? Alle Arbeitspunkte der Aufgabenstellung erfüllt?
- [ ] Gliederung: ≤ 3 Ebenen, kein einzelnes Unterkapitel, Text nach jeder Überschrift, TOC-Umbrüche schön
- [ ] Keine Schusterjungen/Hurenkinder, Silbentrennung geprüft, keine Overfull-Boxes
- [ ] Literaturverzeichnis vollständig, nur zitierte Werke, keine fiktive Quelle
- [ ] Erklärung unterschrieben, Abgabedatum auf Titelblatt korrekt, Datenträger komplett

---

**Mechanisch geprüft (seit 27.11.2026):** Semikolon, Gedankenstrich, ich/wir, Begriffsliste (z. B. Demo, Gamepad),
Gleitobjekte ohne `[htbp]` oder ohne folgendes `\FloatBarrier`, Abbildung/Tabelle ohne `\ref` davor, „X et al.“ im Satz sowie seit 30.11.2026 Schachtelsätze und zu
komplexe erste Sätze (§4.7) meldet `scripts/stil.py`
(läuft in `check.py` mit). Die übrigen Punkte dieser Liste prüft weiter das Modell. Neue Begriffsregeln von Nils
kommen als Zeile in `scripts/stil-begriffe.txt`.

## 12. Projektspezifische Absprachen (von Nils/Betreuer, hier ergänzen)
- 2026-12-01 Platzierung (Nils): Abbildungen und Tabellen stehen im PDF vor dem Text, der sie erläutert, nie dahinter. Umsetzung `\FloatBarrier` nach jedem Gleitobjekt (§6.1).
- 2026-11-30 Lesbarkeit (Nils): keine schwer lesbaren Schachtelsätze, erster Satz im Kapitel/Abschnitt nie zu komplex, lieber weniger Information als unlesbar. Regeln §4.7, Prüfung in `scripts/stil.py`.
- 2026-11-16 Umfang: 60–80 Seiten Text, 80 ist Obergrenze. Entwürfe dürfen länger sein, Nils kürzt selbst (siehe §3.2).
- 2026-11-17 Präzisierung: Entwurf ≈ Endumfang ÷ 0,6, Nils kürzt ca. 40 %; nicht das Mehrfache (§3.2).
- 2026-11-16 Gemeinsame To-do-Liste für Nils: `review/todo-nils.md` (was Nils nachreichen oder entscheiden muss, aus allen Kapitel-Threads).
- **2026-11-23 Betreuertreffen (verbindlich, überschreibt ältere Einträge):**
  - **Umfang:** 60–80 Seiten inkl. Abbildungen und Tabellen, vom ersten Wort der Einleitung bis zum letzten Wort vor dem Literaturverzeichnis. 80 war hart, seit 2026-12-10 gilt 100 als harte Grenze (§3.2). Entwürfe weiter ≈ Endumfang ÷ 0,6.
  - **Keine Nutzerstudie.** Die Arbeit ist technisch, nicht psychologisch. Eine Umfrage wäre nur sinnvoll, wenn ein bestehender Stand verbessert und der Gewinn an Nutzerfreundlichkeit gemessen würde; die Arbeit startet aber bei null, es gibt keinen Vergleich. Dass die Umgebung existiert und funktioniert, ist bereits der Erfolg. Folge: Kap. 8 schrumpft; keine Fragebögen, keine Zufriedenheitsmessung, keine Vorher-Nachher-Bewertung.
  - **Video** (Videodreh) darf als Ergebnis verwendet werden, aber sparsam: ergänzend, nicht als Hauptnachweis.
  - **Erweiterbarkeit nicht direkt belegen.** Als Entwurfsfrage führen („Wie wird die Umgebung modular?“); die Lösung bzw. das Ergebnis ist der Docker-Container. Kein eigener Erweiterbarkeitsnachweis in Kap. 8.
  - **Anhang:** nur relevante Teile der README; im Haupttext für Bedienung auf den Anhang verweisen (§5.2).
  - **Quellen:** GitHub-Repos und offizielle Websites (z. B. Unitree-Support) erlaubt, mit Abrufdatum, bei GitHub mit Commit-Hash (§7.4). Die Betreuerin hat keinen Zugang zur Unitree-Entwicklerdoku.
- **2026-11-23 Nils, Restpunkte geklärt:** K1 Tempus und K2 Aktiv/Passiv bleiben wie die DEFAULTs in §1. K9: Zotero/.bib statt Citavi ist in Ordnung. H3 gilt unverändert, auch beim Videodreh und bei eigenen Arbeitsschritten kein „ich habe …“ oder „wir haben dann …“. K3/K4/K5/K10 durch Referenz-BAs praktisch geklärt. Damit keine offenen Fragen an die Betreuerin.
- 2026-11-11 (Nils): Autorennamen als Satzsubjekt im Fließtext („Collins et al. vergleichen …“, „laut Ayala et al. …“) **möglichst vermeiden**, weil sie den Lesefluss stören. Aussagen sachlich formulieren, die Quelle steht im `\cite{}`. **Nicht verboten:** An einzelnen Stellen, wo die Nennung wirklich Sinn macht (z. B. ein Ansatz wird als Arbeit einer Gruppe eingeführt, Abgrenzung zweier Positionen, Selbstaussage der Entwickler), ist sie in Ordnung – nur nicht als Standardmuster.
- **2026-11-24 Nils, Einstiegssatz:** Erster Satz jedes Kapitels/Abschnitts fasst den Inhalt in einem Satz als Aussage zusammen, wo es sich natürlich anbietet; nie „Im folgenden Kapitel geht es um …“, nie erzwungen (§4.2).

- **2026-11-24 Nils, Satzzeichen:** Keine Semikolons und keine Gedankenstriche (Em-Dash, auch Halbgeviertstrich als Einschub) im Fließtext, auch wo ein Semikolon sprachlich passt. Stattdessen zwei Sätze, Komma oder Doppelpunkt. Der Bis-Strich in Zahlen- und Kapitelbereichen bleibt (§4.3). Gilt für neue Texte und beim Überarbeiten bestehender Kapitel.
- **2026-12-02 Nils, Grafik-Layout:** Genauere Regeln für Innenabstände, Zentrierung von Rahmentiteln, gleiche Größen und Abstände, bündige Kanten und Überlappungen (§6.6), prüfbar mit `scripts/grafikcheck.py`. Anlass: Abb. 7.8 (Titel „IK-Prozess“ nicht mittig zwischen Oberkante und Inhalt, gleich große Kästen nebeneinander als gutes Beispiel).
---

## 13. Praxis aus gut bewerteten FAPS-Bachelorarbeiten ([BA-K], [BA-L])

> Zweck: zeigen, was real akzeptiert wird. Muster übernehmen, nie Text. Wo §1–§11 strenger sind als die Praxis, gilt §13.1.

### 13.1 Spielraum-Matrix (was ist wie verbindlich?)
| Stufe | Regeln | Beleg |
|---|---|---|
| **HART** (nie brechen) | H1 keine erfundenen Quellen; jede fremde Aussage belegt; eigene Worte; kein ich/wir im Text (nur Erklärung); Erklärung unterschrieben; Verzeichnisse vollständig; Abb./Tab. referenziert + Quelle bei Fremdinhalt; Abgabeformalia §9 | Beide BAs halten das durchgehend ein |
| **STANDARD** (einhalten, Vorlage erledigt das meist) | Seitenlayout, Schrift, Römisch/Arabisch, max. 3 Gliederungsebenen, Formelnummern (X.Y), Literaturverzeichnis in Zitierreihenfolge, `[n] [m]` getrennt, Zitat vor/nach Punkt (§7.2), Caption Abb. unten/Tab. oben, Anhang mit Buchstaben | Beide BAs |
| **WEICH** (Empfehlung; Abweichung kostet keine gute Note) | Stil-Verbotsliste §4.3 (beide nutzen „in der Regel“, „beispielsweise“, „aktuell“, „heute“, „offensichtlich“, „essentiell“; [BA-L] 5× „man“); strikt aktiv (beide stark passiv: „wird … erläutert“); striktes Präsens (beide Perfekt/Präteritum für Versuche); ≥ 3 Unterkapitel pro Hauptkapitel ([BA-K] Kap. 9 hat 2; [BA-L] Kap. 3 und 5 haben 0); Kapitelnamen exakt „Grundlagen/Methodik/…“ (beide thematische Titel); Einleitung ≤ 3 S. ([BA-K] 4 S.); Zahlen ≤ 12 ausschreiben; DIN 461 | Beide BAs |
| **OPTIONAL** | Kurzfassung (keine BA hat eine); Lebenslauf (nur [BA-L]); Symbolverzeichnis (nur [BA-K]); separates Quellenverzeichnis für Webquellen (nur [BA-K]) | – |

Agent-Konsequenz: Bei WEICH-Regeln Text nicht zwanghaft umbauen, wenn er dadurch schlechter lesbar wird. Bei neuen Texten trotzdem die §4-Regeln als Default anwenden (kostet nichts, wirkt professioneller). Abweichungen von HART nie.

### 13.2 Gliederung der Referenzarbeiten
**[BA-K]** (Entwicklung/Implementierung, LaTeX):
1 Einleitung (1.1 Motivation · 1.2 Zielsetzung · 1.3 Aufbau der Arbeit) → 2 Autonome Navigation von Flugrobotern → 3 Wahrnehmung des Umfeldes → 4 Aktuelle Konzepte zur Pfadplanung (= Grundlagen + SdT, thematisch auf 3 Kapitel verteilt, ~22 S. ≈ 30 %) → 5 Ausgangssituation und Architektur (Vorgängerarbeiten im Projekt, endet mit abgeleitetem Handlungsbedarf) → 6 Konzept zur Kollisionsvermeidung (2 Lösungsvarianten) → 7 Umsetzung der Konzepte → 8 Evaluation (8.1 Simulation · 8.2 Realversuche · 8.3 Ergebnisdiskussion) → 9 Zusammenfassung und Ausblick (9.1 · 9.2) → Literaturverzeichnis → Quellenverzeichnis (Web, [Q1]…) → Anhang A Vollständige Messungen.

**[BA-L]** (Versuchsreihe/Optimierung, Word):
1 Einleitung (1.1 Einleitungsgedanke · 1.2 Zielstellung und Rahmenprojekt · 1.3 Aufbau) → 2 Stand der Technik (2.1 Rechnerarchitekturen · 2.2 KNN mit 6 Unterpunkten, letzter = verwandte Anwendungen; ~33 S. ≈ 40 %) → 3 Handlungsbedarf und Anforderungen (eigenes Kapitel, 2 S., ohne Unterkapitel) → 4 Implementierung … (4.1 Software · 4.2 Datensatz · 4.3–4.6 Versuchsblöcke; Methodik + Ergebnisse + Diskussion zusammen, ~42 S.) → 5 Zusammenfassung und Ausblick (ohne Unterkapitel) → Literaturverzeichnis → Anhang A–C (Abbildungen) → Anhang D (Inhalt Datenträger) → Lebenslauf.

Gemeinsame Muster (übernehmen):
- **Einleitung = 3 Unterkapitel: Motivation → Zielsetzung (inkl. Rahmenprojekt) → Aufbau der Arbeit.** Aufbau-Abschnitt beschreibt jedes Kapitel in 2–4 Sätzen mit Kapitelnummer.
- **Kapiteltitel thematisch** statt generisch („Wahrnehmung des Umfeldes“ statt „Grundlagen“). Für Nils' Repo: Dateinamen bleiben, `\chapter{}`-Titel dürfen thematisch sein.
- **Grundlagen und SdT dürfen verschmelzen** und über mehrere Kapitel verteilt sein; SdT endet mit „verwandte Arbeiten/Anwendungen“ direkt vor dem Handlungsbedarf.
- **Vorgängerarbeiten im Projekt** (andere FAPS-Abschlussarbeiten) werden explizit als Ausgangslage beschrieben und zitiert ([BA-K] Kap. 5, [BA-L] Quelle [3] = frühere BA). Graue Literatur ist hier üblich und ok.
- **Handlungsbedarf mit quantifizierten Anforderungen**: [BA-L] leitet aus Literatur (85 % Genauigkeit in [58]) + eigener Rechnung (Binomialverteilung → 99,9 %, max. 33 ms/Bild) messbare Anforderungen ab. [BA-K] setzt Zielwert 20 Hz aus Literatur. → Starkes Muster: Anforderungen als Zahlen, später im Schluss explizit dagegen prüfen.
- **Ehrliche Zielverfehlung ist ok**: [BA-K] erreicht die selbst gesetzten 20 Hz nicht (max. ~10 Hz) und schreibt das klar in Diskussion + Zusammenfassung, mit Ursachen und Optimierungsansätzen. Gut bewertet.
- **Diskussion muss nicht eigenes Kapitel sein**: [BA-K] als 8.3 „Ergebnisdiskussion“ im Evaluationskapitel; [BA-L] pro Versuchsblock.
- **Zusammenfassung** fasst kapitelweise zusammen („In Kapitel 4 …“) und prüft am Ende gegen die Anforderungen aus dem Handlungsbedarf. Ausblick = konkrete, technisch begründete Verbesserungsvorschläge (Konjunktiv „könnte“ dort normal). Länge 3–4 S.

### 13.3 Muster für Versuchs-/Evaluationskapitel ([BA-L] sehr sauber)
- Pro Versuchsblock (eigenes Unterkapitel 4.x.y) drei fett gesetzte, unnummerierte Zwischenüberschriften: **Versuchsaufbau → Ergebnisse → Diskussion**. LaTeX: `\paragraph*{Versuchsaufbau}` oder `\textbf{…}`-Zeile, NICHT als 4. Gliederungsebene nummerieren.
- Versuche durchnummeriert („Versuch 1 … 19“) und über Kapitel hinweg referenzierbar („Netzarchitektur nach Versuch 8“).
- Versuchsaufbau als **Parametertabelle** (Spalten = Versuche, Zeilen = Parameter); nur geänderte Parameter hervorheben.
- Ergebnisse als **Ergebnistabelle** mit identischen Kennzahlen in jedem Block (vergleichbar) + Text, der die wichtigsten Zahlen nennt (absolut und relativ: „51 min statt 7 h, ca. 12 %“).
- Rohverläufe/Trainingskurven in den Anhang, im Text verweisen („Anhang B – Abbildung 1“).
- Diskussion erklärt Ursachen mit Rückbezug auf Grundlagenkapitel („Dies beruht auf den in Kapitel 2.1.1 und 2.1.2 erläuterten Architekturen“) und leitet Konsequenz für den nächsten Versuch ab („Aus diesem Grund werden … im Folgenden ausschließlich mit GPU …“).
- Feldtest/Realtest: qualitative Beobachtungen tabellarisch nach Szenario, danach Diskussion jeder Auffälligkeit mit Ursachenhypothese („vermutlich“, „lässt sich erklären durch“ – vorsichtige Formulierung in der Diskussion ist ok).
- [BA-K]: Simulation zuerst, dann Realversuch; gleiche Kennzahlen in beiden; vollständige Messreihen im Anhang, im Text nur repräsentative Messung + Übersichtstabelle („vollständige Messungen im Anhang“ in der Tabellenüberschrift).
- Testumgebung (Hardware: CPU, RAM, GPU, OS, Softwareversionen) explizit angeben → Reproduzierbarkeit.

### 13.4 Abbildungen, Tabellen, Formeln, Code in der Praxis
- Captions: [BA-L] = Titel + 1–2 erklärende Sätze (entspricht [CS]/[LF], **bevorzugen**); [BA-K] = nur kurzer Titel (auch akzeptiert).
- Quellenangabe direkt in der Caption: `[12]`, `nach [4]`, `in Anlehnung an [12]` (nachgezeichnet/vereinfacht). Beide nutzen das konsequent. Eigene Fotos/Grafiken ohne Quelle.
- Teilabbildungen mit a) / b) und Untertitel ([BA-K]).
- Diagramme: zwei y-Achsen möglich (Rechenzeit + expandierte Knoten über Flugzeit), Achse „Größe in Einheit“ ([BA-K]).
- Formeln: [BA-L] mit „mit:“-Variablenliste unter jeder Formel (wie [LF]) und Einleitungssatz „ergibt sich in Anlehnung an [14] zu:“ → fremde Formeln werden zitiert! [BA-K] mit Symbolverzeichnis statt Liste. Beides ok; Variablen müssen erklärt sein.
- **Code**: [BA-L] zeigt Quellcode-Ausschnitte (≤ 30 Zeilen) mit Zeilennummern und erklärt danach im Text zeilenweise („In Zeile 21 wird …“); dort als „Tabelle“ beschriftet (Word-Notlösung). In LaTeX besser `listings`/`minted` mit eigenem Verzeichnis oder als Abbildung; vorher mit Nils klären, Paket ist in der Vorlage nicht geladen. [BA-K] zeigt keinen Code, sondern Architektur- und Ablaufdiagramme → für Software-Arbeiten Diagramme > Code.
- Technische Daten (Hardware, Kamera, Rechner) im Fließtext mit Datenblatt-/Webquelle.
- Anhang-Abbildungen: [BA-L] „Anhang A – Abbildung 1“ (wie [LF]); [BA-K] „A.1“ im Abbildungsverzeichnis. Beides akzeptiert.

### 13.5 Zitieren & Quellen in der Praxis
- Getrennte Klammern `[2] [3]`; Absatzbeleg nach dem Punkt `… Folgen. [3]`; Satzbeleg vor dem Punkt. Auch Kombination: Satzbelege im Absatz + Absatzbeleg am Ende ([BA-K] „… [7] [11]. [12] [20]“). Häufig: ganze Absätze aus einem Lehrbuch mit Absatzbeleg am Ende.
- Quellenmix: Lehrbücher und Dissertationen für Grundlagen, Journal-/Konferenzpaper (IEEE, Springer) für SdT, Webseiten für Produkt-/Softwaredaten (ROS-Wiki, Hersteller, sogar Amazon-Produktseite für Preisangabe in [BA-K]; Tech-Blogs in [BA-L]). → Webquellen für technische Fakten/Produktdaten werden toleriert; für wissenschaftliche Aussagen trotzdem Paper/Bücher.
- [BA-K] trennt Literaturverzeichnis `[n]` und Quellenverzeichnis `[Qn]` (Webseiten). In biblatex machbar (`\printbibliography[nottype=online]` + zweites mit `type=online` und eigenem Präfix); nur auf Wunsch von Nils.
- Webquellen mit URL + Abrufdatum („Aufgerufen am 04.02.2019“ / „Überprüfungsdatum“) → biblatex `urldate`.
- Umfang Literatur: [BA-K] 38 + 13 Webquellen, [BA-L] ~70 Quellen. Richtwert für eine BA: 40–70.
- Fachbegriffe: englischer Originalbegriff bei Einführung in Klammern „(engl. unmanned aerial vehicle)“ ([BA-K]); Abkürzung danach konsequent.

### 13.6 Sprache in der Praxis (realistische Messlatte)
- Beide schreiben überwiegend Präsens + Vorgangspassiv („wird … erläutert“, „werden … gemessen“); Versuchsdurchführung im Perfekt/Präteritum Passiv („sind … durchgeführt worden“, „wurden … gesetzt“). → K1-Default bestätigt.
- Kapitel- und Abschnittseinleitungen mit Vorschau („Im Folgenden wird zunächst … und anschließend … eingegangen.“) und Überleitungssätze am Kapitelende zum nächsten Kapitel ([BA-K] durchgehend). Überleitungen am Kapitelende übernehmen; für den Einstieg gilt aber Nils' Regel aus §4.2: inhaltlicher Zusammenfassungssatz statt Ankündigung.
- Querverweise sehr häufig („vgl. Abbildung 3.3“, „siehe Kapitel 2.2.5“, „wie in Kapitel 2.3 erläutert“). → Mit `\ref` großzügig verknüpfen.
- Anschauliche Analogien in Grundlagen erlaubt ([BA-K]: menschliche Navigation durch eine Stadt als Analogie zu globalem/lokalem Pfadfinder).
- Formulierungen „Im Folgenden soll … erläutert werden“ ([BA-L], sehr häufig) sind akzeptiert, aber „wird … erläutert“ ist knapper → bevorzugen. Als erster Satz eines Kapitels/Abschnitts nicht verwenden (§4.2, Einstiegssatz).
- Fehler, die trotzdem durchgingen (nicht nachmachen): Tippfehler im Abkürzungsverzeichnis, uneinheitliche Zitierreihenfolge „[10] [9]“, „essentiell“/„extrem“-Wertungen, Beispiel-Aufzählungen statt MECE.

### 13.7 Umfang & Gewichtung (Referenzwerte)
| | [BA-K] | [BA-L] | Vorgabe |
|---|---|---|---|
| Textseiten | ~74 | ~83 | 60–80 [GS] |
| Einleitung | 4 S. | 3 S. | 2–3 [LF] |
| Grundlagen + SdT | ~22 S. (~30 %) | ~33 S. (~40 %) | ~1/3 [GS] |
| Eigener Teil (Konzept/Umsetzung/Versuche/Diskussion) | ~44 S. | ~45 S. | ~2/3 [LF] |
| Zusammenfassung + Ausblick | 4 S. | 3 S. | ≤ 3 [LF] |
| Abbildungen / Tabellen im Text | ~35 / 3 | 24 / 21 | – |
| Anhang | 24 Messdiagramme | Netzarchitekturen, Trainingskurven, Feldtestbilder, Datenträgerliste | – |
