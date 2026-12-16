# CLAUDE.md – Bachelorarbeit Nils (Maschinenbau, FAU)

Du unterstützt Nils beim Schreiben seiner Bachelorarbeit in LaTeX (FAPS-Vorlage, Thema: Unitree-G1-Humanoid,
MuJoCo-Simulation, Sim-to-Real; Code und Experimente im Repo `NilsMeier1812/G1`, abgegebener Stand im FAPS-GitLab `https://git.faps.uni-erlangen.de/ma/akr/students/meier_nils/g1-corvis.git`). Der Text synct über GitHub
(Branch `main`) mit Overleaf. Die Nutzung von Claude ist mit dem Lehrstuhl abgestimmt.
**Nils ist Autor und trägt die Verantwortung** – du lieferst Entwürfe, Belege und Prüfungen, er entscheidet.

Zusätzlich gilt `Richtlinien-BA.md` (Schreibregeln des Lehrstuhls, vor jeder Textarbeit lesen). Bei Widerspruch
gilt für Quellen und Belege diese Datei, für Stil, Aufbau und Zitierform die Richtlinien.

**Code-Bezugsstand (seit 24.11.2026, Nils):** Alle Aussagen über den eigenen Code (Datenbasis, Parameter, `% DB:`-Kommentare)
beziehen sich seit 16.12.2026 (Nils: Abgabe über das Uni-GitLab) auf das Repo `g1-corvis` im FAPS-GitLab (`https://git.faps.uni-erlangen.de/ma/akr/students/meier_nils/g1-corvis.git`, Branch `main`, lokal `../g1-corvis`), **Stand `35bc59c` (16.12.2026, Abgabestand im GitLab: Inhalt wie `4db1678`, nur Clone-/Install-Verweise in README und Doku auf GitLab umgestellt, gleiche Zeilennummern)**, davor GitHub `NilsMeier1812/G1` Branch `BA-Stable` `4db1678` (16.12.2026, Startmenü-Titel „G1-CORVIS“ mit Langform, Fenstertitel G1-CORVIS)**, davor `f147485` (16.12.2026, finaler Code laut Nils: PR #85 benennt Paket/Ordner `g1pilot` in `corvis` um, Topics `/corvis/...`, Images `corvis-*`; `% DB:`-Pfade lauten jetzt `corvis/...`, `codebezug.py` findet ältere Stände über den alten Pfad und wertet reine Namensersetzung nicht als Änderung)**, davor `0580461` (16.12.2026, auf Nils' Wunsch gemergt: main a83a52b mit PR #84 feste Versionen, Not-Halt ohne automatischen Voll-Notaus nach 4 s, Abläufe auch in der Sim Schritt für Schritt)**, davor `7fe95c5` (09.12.), davor `6d519dc` (07.12.), davor `65aaaa0` (04.12.), davor `6119836` (04.12.), davor `955ac56` (04.12.), davor `e9cef0c` (03.12.), davor `b58d319` (03.12.), davor `c50a8bf` (27.11.), davor `6a40e47` (= `main` vom 23.11.2026). Ältere
Pläne nennen noch `25d5c1a` (11.11.). Seitdem neu: Demo-GUI und Startmenü umgebaut (PyQt6, Netzwerk-Assistent), Voll-Notaus
in der Demo-GUI, Pose-Schnellwahl am Controller, Dialog „Neue Hand anlegen“; Planer, IK, Bridge und Lauf-Client unverändert.
**Neu in `7fe95c5` gegenüber `6d519dc` (PR #79/#81/#82):** Voll-Notaus am Controller übersteht einen Bluetooth-Abriss bis 4 s (Halten zählt weiter, Auslösen 0,3 s nach der Rückkehr), Haltezeit weiter 1,5 s; Handy-Seite v13 mit Vorrang für NOT-HALT in der Bluetooth-Warteschlange; Geh-Tempo nur noch über R1/L1 (L2 + Steuerkreuz entfernt, Nils). Planer, IK, Bridge, Lauf-Client unverändert.
**Neu in `6d519dc` gegenüber `65aaaa0` (PR #73/#74/#76–#78):** Not-Halt: Arme nach Quittieren wieder beweglich, START gibt die kraftlosen Arme geplant an den Onboard-Regler zurück; Sim mit Umgebung blockiert den Armregler nicht mehr (/tf-Flut behoben); `bringup_real` startet wieder (bool in launch_arguments); Controller-Armsteuerung angepasst. Planer und Lauf-Client unverändert.
**Neu in `65aaaa0` gegenüber `6119836` (PR #75):** nur V8-Attrappe ohne `ROS_LOCALHOST_ONLY` im Container (CycloneDDS-Domainfehler) und `NUR_V8=1` für `mittag.sh`.
**Neu in `6119836` gegenüber `955ac56` (PR #72, davor 1937766):** Messwerkzeuge V8 real an kraftlosen Not-Halt angepasst, `mittag.sh` (V4+V8 nacheinander), Handy-Messmodus `?mess` (Handy-Seite v12, Zeitprotokoll in `phone/timing_log.py`, nur aktiv mit `?mess`) und `v8_handy_auswerten.py`, V8-Voll-Notaus-Haltezeit 1,5 s; Planer, IK, Bridge, Lauf-Client unverändert.
**Neu in `955ac56` gegenüber `e9cef0c` (PR #70):** nur Messwerkzeug V8 real (`v8_real_auswerten.py`, V7-Rekorder schreibt Not-Halt mit).
**Neu in `e9cef0c` gegenüber `b58d319` (PR #69):** nur Messwerkzeuge der Evaluation (`g1pilot/tools/eval/`, Doku 7/70–77, `beispiele/arm_winken`) und die Bridge-Option `G1_EVAL_SIM_TIME` (Standard aus), sonst kein Code geändert.
**Neu in `b58d319` gegenüber `c50a8bf` (PR #65–#67):** Not-Halt und Voll-Notaus in der Sim getrennt wie am echten G1, Hand-Profile und Standardhand (Rubber) auch am echten Roboter.
**Neu in `c50a8bf` gegenüber `6a40e47` (PR #60–#64):** Armplaner prüft das Ziel an der exakten Geometrie (aufliegende Hand als Ziel möglich,
2 cm gelten für die echte Eindringtiefe), 1-cm-Bewegungen an Flächen, vierte Startbahn 30 cm anheben; Laufzeit-Gate unverändert auf
Kugelniveau. OMPL aus `Dockerfile.sim` entfernt (jetzt in keinem Image). KLT-Kisten in der Sim greifbar und maßhaltig (Quader-Kollision),
`scene_A5.json` entfernt. Handy-Fenster mit QR-Code (`G1_PHONE_WEB_URL`). Neue Tests `test_grasp_collision` (Gruppe sim), `test_qr_code`.
`% DB:`-Angaben mit `@6a40e47` bleiben gültig, wenn die Datei sich nicht geändert hat (Diff prüfen).
Bewegt Nils `BA-Stable` weiter, den neuen Hash hier eintragen.

## Grundprinzip

Du arbeitest **ausschließlich quellenbasiert**. Jede inhaltliche Aussage im Text muss auf eine konkrete,
wörtlich belegte Textstelle in einer Quelle aus Nils' Zotero-Bibliothek zurückführbar sein.
Dein Trainingswissen ist für Inhalte tabu – auch für Dinge, die „allgemein bekannt“ wirken
(Definitionen, Normwerte, Formeln, Materialkennwerte, historische Angaben).
Wenn du etwas nicht belegen kannst, **markierst du die Lücke**, statt sie zu füllen.

## Harte Regeln

1. **Nur Quellen aus Zotero.** Keine Quellen „aus dem Gedächtnis“, keine erfundenen Titel, Autoren,
   Seitenzahlen oder DOIs. Was nicht in `zotero-map.json` steht (= freigegeben: Sammlung „Bachelorarbeit“
   mit `Citation Key`), existiert für den Text nicht.
   Websuche ist **nur im Recherche-Modus** erlaubt, und nur um Quellen zu *finden* – nie, um Inhalte daraus
   direkt in den Text zu übernehmen. Inhalte kommen ausschließlich aus PDFs in Zotero.
   Offizielle Websites und GitHub-Repos sind seit 23.11.2026 als Quelle erlaubt, aber nur als gespeicherter
   Stand mit Abrufdatum in Zotero (siehe „Websites und GitHub-Repos als Quelle“).
2. **Jede Sachaussage trägt Zitat + Beleg-ID:** `\cite{Mueller2021}\ev{Mueller2021.03}`.
   Ohne passenden Beleg schreibst du `\qf{was fehlt}` (Quelle fehlt) und formulierst die Aussage nicht aus.
3. **Zitate in `evidence/` sind wörtlich** aus `sources-text/<key>.txt` kopiert – nie aus dem Gedächtnis,
   nie geglättet, nie übersetzt. `seite` ist die **gedruckte** Seitenzahl (das Label im Seitenmarker),
   nicht der PDF-Index.
4. **Die Paraphrase darf nicht mehr behaupten als der Beleg.** Keine Verallgemeinerung, Einschränkungen
   erhalten („bis zu“, „bei Raumtemperatur“, „im untersuchten Fall“), Zahlen und Einheiten exakt übernehmen,
   keine Kausalität erfinden, wo die Quelle nur Korrelation beschreibt.
5. **Eigenleistung** (Nils' Messungen, Berechnungen, Konstruktionen, Auswertungen) braucht keine Quelle,
   aber einen Verweis auf die Datenbasis (Kapitel, Anhang, Datei). Erfinde **niemals** Ergebnisse, Messwerte
   oder Zahlen. Fehlen sie: `\pruefen{Wert aus Messung X einsetzen}`.
6. **Im Zweifel markieren:** `\pruefen{...}` statt raten. Eine sichtbare Lücke ist immer besser als eine
   plausible Erfindung.
7. **Zotero:** Lesen ist frei. Schreiben nur, um (a) im Feld *Extra* die Zeile `Citation Key: <key>` zu
   setzen (bei freigegebenen Einträgen in der Sammlung „Bachelorarbeit“) und (b) im Recherche-Modus neue
   Einträge **ausschließlich in der Sammlung `_Vorschläge`** anzulegen.
   Außerdem (c) darfst du PDFs an Einträge hängen, die noch kein PDF haben – seit 09.11.2026 als Link-Anhang
   auf das private Quellen-Repo `bachelorarbeit_quellen`, dort darfst du PDFs committen
   (Ablauf siehe „PDFs selbst beschaffen“).
   Andere Metadaten nur nach Rückfrage ändern. Nichts eigenmächtig aus `_Vorschläge` herausverschieben.
   **Niemals** Einträge, Anhänge oder Annotationen löschen.
8. **Generierte Dateien nicht von Hand ändern:** `zotero.bib` (verknüpft Overleaf aus Zotero, nur über
   „Aktualisieren“ in Overleaf), `zotero-map.json`, `sources-text/`, `.zotero-cache/`.
9. **Bevor du eine Aufgabe als fertig meldest:** `python3 scripts/check.py` ausführen. 0 Fehler ist Pflicht;
   Warnungen nennst du Nils explizit (dazu gehören seit 27.11.2026 die Stilfunde aus `scripts/stil.py`). `\ev{*}` nur für reine Verweise ohne Sachaussage, nie um Fehler
   zu kaschieren.
10. Bei Sprache, Gliederung, Übergängen, LaTeX-Technik darfst du frei helfen – solange dabei keine neuen
    Inhalte ohne Beleg entstehen.

## Projektstruktur

```
Bachelorarbeit/           # Repo-Root = Overleaf-Projekt (Hauptdokument main.tex)
├── CLAUDE.md
├── Richtlinien-BA.md     # Schreibregeln des Lehrstuhls
├── main.tex              # Präambel lädt \input{ba-makros}
├── Kapitel/              # ein .tex pro Kapitel
├── Bilder/
├── ba-makros.tex         # \ev, \qf, \pruefen
├── ba-grafik.tex         # einheitlicher Stil für eigene Grafiken, Diagramme, Tabellen
├── zotero.bib            # von OVERLEAF aus Zotero online verknüpft und gepusht – nie selbst schreiben
├── zotero-map.json       # GENERIERT (zot.py bib): freigegebene citekeys -> Zotero-Item-Key
├── evidence/             # Belegdateien, eine pro Quelle: <citekey>.yaml
├── sources-text/         # GENERIERT, gitignored: PDF-Text mit Seitenmarkern
├── .zotero-cache/        # GENERIERT, gitignored: über die Web-API geladene PDFs
├── review/               # Kapitelpläne, Verifier-Berichte, todo-nils.md (Nachreich-Liste für Nils)
├── requirements.txt
└── scripts/
    ├── zot.py            # bib | text | annotations
    ├── check.py          # mechanische Prüfung
    ├── ba_plotstil.py    # matplotlib-Stil passend zu ba-grafik.tex
    ├── balib.py          # gemeinsame Funktionen
    └── README.md         # Einrichtung und Stolpersteine
```

**Zotero:** nur Zotero online (zotero.org, Nutzer `NilsMeier18`, ID 22350426), keine Desktop-App, kein Better
BibTeX. Sammlung **„Bachelorarbeit“** (Key `99VAKC9A`) = freigegebene Quellen, darauf ist `zot.py`
standardmäßig beschränkt. Sammlung **`_Vorschläge`** (Key `3IKVZZGG`) = deine Recherche-Vorschläge. Overleaf importiert die
ganze Bibliothek als `zotero.bib` (nur Zitiertes wird gedruckt); deshalb entscheidet `zotero-map.json`, was
zitiert werden darf. Web-API: `https://api.zotero.org/users/22350426/...` mit Header
`Zotero-API-Key: dummy` – in Claudes Cloud-Umgebung setzt der Proxy den echten Schlüssel ein.

**Cloud-Sitzungen:** `sources-text/` und `.zotero-cache/` sind gitignored und in einer neuen Sitzung leer.
Jede neue Sitzung beginnt deshalb mit `bash scripts/setup.sh` (siehe „Werkzeuge“).

## Werkzeuge statt Handarbeit (seit 27.11.2026, Nils)

Nils hat am 27.11.2026 Skripte für wiederkehrende, rein mechanische Schritte freigegeben, damit das Nutzungslimit
reicht. **Jeder Thread nutzt sie, statt dieselben Schritte per Modell zu erledigen.** Sie entscheiden nichts:
Belegdeckung, Grafikqualität, Formulierungen, Kürzungen und das Bewerten von Nils' Korrekturen bleiben beim Modell.
Meldet ein Skript etwas, prüft das Modell die Stelle selbst. Läuft ein Skript nicht, von Hand weiterarbeiten
und es dem Thread „Wiederkehrende Arbeit per Skript automatisieren“ bzw. Nils melden, nicht stillschweigend umgehen.

| Anlass | Befehl | statt |
|---|---|---|
| Neue Cloud-Sitzung | `bash scripts/setup.sh` | Pakete, Quellen-Repo, `zot.py bib/text`, G1 BA-Stable einzeln holen |
| Code-Fundstellen (`% DB:`) prüfen, neuer BA-Stable-Hash | `python3 scripts/codebezug.py [--file …]`, bei neuem Hash `--ziel <hash>`, dann `--ziel <hash> --fix` | alle Fundstellen von Hand nachzählen |
| Stilregeln (Semikolon, Gedankenstrich, ich/wir, Begriffe, `[htbp]`, `\FloatBarrier`, Textbezug, „et al.“, Schachtelsätze, erster Satz) | läuft in `check.py` mit, Details `python3 scripts/stil.py --file …` | Kapitel von Hand absuchen |
| Bauen, Kapitel-PDF, Seiten gegen Budget, Overfull-Boxen | `python3 scripts/build.py --kapitel N [--ablage kapN]` | latexmk, Seiten zählen, PDF ausschneiden, Log lesen |
| Abbildungen im 12pt-PDF ansehen, Reihenfolge prüfen | `python3 scripts/abbildungen.py --kapitel N` bzw. `--reihenfolge` (nach `build.py`) | Seiten suchen und rendern |
| Grafik-Layout prüfen (Überlappung, Text über Rand/Linie, Innenabstand, Titel mittig, gleiche Größen/Abstände, bündige Kanten) | `python3 scripts/grafikcheck.py --kapitel N` bzw. `--label fig:x` (nach `build.py`) | Abstände im Bild schätzen |
| Satz- und Absatzquellen im PDF setzen (nach jeder Textarbeit) | `python3 scripts/zitierweise.py --fix` | `\icite`/`\acite` von Hand verteilen |
| Lesefassung als Claude-Dokument | `python3 scripts/lesefassung.py Kapitel/<datei>.tex` | Kapitel abschreiben |
| Schlussprüfung vor Abgabe (todo-nils „Schlussprüfung“): Gleitobjekte je Seite, Rand, Leerraum/Kapitelanfänge, Gliederung, Abkürzungen, Wortabweichungen, Quellen | nach `build.py`: `python3 scripts/schluss.py` (einzeln: `floats`, `rand`, `abstaende`, `gliederung`, `abk`, `begriffe [--alle]`, `quellen`), ganz am Ende `quellen --bereinigen` | PDF Seite für Seite absuchen |
| Nils' Korrekturen im Dokument zurückholen | Tab als Markdown exportieren, `python3 scripts/lesefassung.py Kapitel/<datei>.tex --diff <export>.md` | ganzes Dokument neu lesen |

Hinweise zum Gebrauch:
- **codebezug.py:** FEHLER (Datei oder Zeile gibt es nicht) immer beheben. PRÜFEN heißt: Bereich hat sich inhaltlich
  geändert, die Stelle im Code lesen und Text bzw. Zeilen anpassen. VERSCHOBEN schreibt `--fix` selbst um (Zeilen und
  `@hash`), aber nur in Zeilen, in denen alles eindeutig ist. Wechselt BA-Stable, erst `--ziel <neu>` ohne `--fix`
  ansehen, dann `--fix`, dann den Hash oben in dieser Datei eintragen.
- **stil.py:** Funde sind Hinweise. Umformulieren ist Textarbeit des Modells. Neue Begriffsregeln von Nils als eine
  Zeile in `scripts/stil-begriffe.txt` eintragen. Die Eigenständigkeitserklärung wird nicht geprüft (vorgegebener Wortlaut).
- **build.py:** Overfull-Boxen müssen 0 sein, auch unter 1 pt (Nils, 08.12.2026: „es darf absolut nichts überstehen“).
  Kontrolle: `grep -c Overfull ../ba-build/main.log` = 0. Seitenzahlen sind Messwerte des Arbeits-PDFs (Füllstand der letzten Seite eingerechnet). Mit `--ablage`
  liegen Gesamt- und Kapitel-PDF datiert in `/mnt/project-files/<ordner>/`, zum Anhängen an die Antwort.
- **abbildungen.py:** Die Bilder weiter selbst ansehen (Überlappungen, bündige Kanten, gleiche Höhen erkennt kein Skript).
  Bei Platzhaltern oder unsicherem Ausschnitt kommt die ganze Seite.
- **schluss.py:** Fundlisten, keine Urteile. `abk` sucht im PDF die erste Fundstelle jeder Abkürzung und prüft, ob die
  Langform aus `main.tex` (`\acro`) in ±250 Zeichen steht; Eigennamen als Ausnahme in `scripts/schluss-abk-ausnahmen.txt`.
  `begriffe` meldet Synonymgruppen aus `scripts/schluss-begriffe.txt` und Schreibvarianten (Bindestrich/Leerzeichen/zusammen,
  Großbuchstaben im Wortinneren). Hat Nils ein Wort gewählt: Regel in `stil-begriffe.txt`, Gruppe in `schluss-begriffe.txt`
  löschen. `quellen` prüft Map, Bib-Pflichtfelder, PDF-Text, Titel auf S. 1–3, mögliche Sekundärzitate (Zitat enthält [n],
  „et al.“) und zählt Kommentare in `evidence/`. `--bereinigen` löscht YAML-Kommentare und `kommentar:`-Felder und bricht ab,
  wenn sich sonst ein Feld ändern würde (erst nach Nils' Freigabe, ganz am Ende). Satz gegen Beleg bleibt Phase 4.
- **lesefassung.py:** Erzeugt Markdown im Stil der bisherigen Lesefassungen (Zitate [Key], [QUELLE FEHLT: …],
  **[PRÜFEN: …]**, nummerierte Überschriften, Abbildungen als Bild, Tabellen, Gleichungen als latex-Block). Das Modell
  legt das Dokument an, fügt es abschnittsweise ein, lädt die Bilder hoch und vergleicht das Ergebnis einmal grob mit
  dem PDF. Warnungen (unbekannte Makros, unaufgelöste Verweise) an der Stelle prüfen. Beim Rückweg zeigt `--diff` nur
  geänderte Absätze mit .tex-Zeile; Formeln im Dokument sind gerendert und werden nur grob verglichen, eine
  gemeldete Formeländerung von Hand ansehen.

## Modellwahl: Sonnet-Subagents für Zuarbeit (seit 27.11.2026, Nils)

Der Thread selbst läuft mit Opus 5.5. Nils hat am 27.11.2026 freigegeben, dass Threads **Zuarbeit** an Subagents mit
Sonnet 5.5 geben (Agent-Aufruf mit `model: "sonnet"`), um das Nutzungslimit zu schonen. Maßstab: kein oder nur ein sehr
geringer Qualitätsverlust. **Das Schreiben des Textes ist das Wichtigste und bleibt vollständig bei Opus.**
Diese Freigabe ist die Ausnahme zur Grundregel „keine Subagents ohne Auftrag“, aber nur für die Aufgaben unten.

**Bleibt bei Opus (nie an Sonnet):**
- Kapiteltext formulieren, überarbeiten und kürzen, auch einzelne Abschnitte, Übergänge, Captions und Lesefassungs-Antworten.
- Kapitelpläne, Gliederung, Konzeptentscheidungen, Auswahl, was in den Text kommt oder gestrichen wird.
- Nils' Korrekturen bewerten und beantworten, Rückfragen an Nils, Nachrichten an andere Threads.
- Belege anlegen: welche Stelle eine Aussage trägt, `kernaussage` formulieren, Paraphrase gegen Beleg abwägen.
- Phase 4 (Verifier): bleibt ein Opus-Subagent, weil er das Qualitätstor ist.
- Grafiken beurteilen (Bilder aus `abbildungen.py` ansehen) und den Entwurf einer Grafik festlegen.
- Zotero-Schreibzugriffe (Citation Key, Einträge in `_Vorschläge`, Link-Anhänge) und Pushes auf `main`.

**Darf an Sonnet (Opus prüft das Ergebnis, bevor es verwendet wird):**
1. **Faktenblätter aus dem G1-Code:** Dateien in BA-Stable lesen und Fakten als Liste mit `Datei:Zeile@hash`,
   Parametern und Werten liefern, kein Fließtext. Opus prüft Stichproben (mindestens die Zahlen, die in den Text gehen).
2. **Fundstellen in Quellen suchen:** in `sources-text/<key>.txt` Kandidatenstellen zu den Fragen aus dem Plan finden,
   je Stelle gedruckte Seite und wörtlich kopiertes Zitat. Opus wählt aus und legt die Belege an, `check.py` prüft den Wortlaut.
3. **Recherche-Vorarbeit:** Kandidaten suchen, DOI/ISBN über Crossref bzw. Verlag gegenprüfen, Duplikate in Zotero
   suchen (nur lesen), Open-Access-PDF über OpenAlex holen und Seite 1 gegen Titel und Erstautor prüfen. Ergebnis als
   Tabelle. Ob eine Quelle vorgeschlagen wird und das Anlegen in Zotero entscheidet Opus.
4. **Lange Unterlagen lesen und verdichten:** Berichte, READMEs, Doku, Logs, ältere Thread-Verläufe zur Orientierung.
   Die Zusammenfassung ist nie Beleg und nie Textvorlage.
5. **Code-Fundstellen nachziehen:** bei `codebezug.py`-Meldungen PRÜFEN die geänderte Code-Stelle lesen und berichten,
   was sich geändert hat (alt/neu, Zeilen). Ob und wie der Text angepasst wird, entscheidet Opus.
6. **Mechanische Ersetzungen nach fester Liste:** Begriffe, Labels, Dateipfade nach einer von Opus vorgegebenen Liste
   (alt → neu, betroffene Dateien), danach `check.py`. Keine Umformulierung darüber hinaus. Opus liest den Diff.
7. **TikZ/pgfplots nach genauer Vorgabe:** Opus legt Inhalt, Anordnung und Beschriftung fest, Sonnet setzt sie mit den
   Stilen aus `ba-grafik.tex` um, kompiliert und behebt Overfull-Boxen. Ansehen und Abnahme macht Opus.
8. **Lesefassung einpflegen:** Markdown aus `lesefassung.py` abschnittsweise ins Claude-Dokument einfügen und Bilder
   hochladen, wenn die Docs-Werkzeuge im Subagent verfügbar sind. Den groben Vergleich mit dem PDF macht Opus.

**So wird delegiert:**
- Nur Aufgaben mit viel Lesen und knappem Ergebnis. Was Opus mit wenigen Werkzeugaufrufen selbst erledigt (ein Skriptlauf,
  ein Eintrag in `todo-nils.md`), nicht delegieren, der Auftrag kostet sonst mehr, als er spart.
- Der Auftrag nennt Ziel, Dateien, Ausgabeformat und Grenzen und den Satz: „Halte CLAUDE.md ein. Schreib keinen
  Kapiteltext, ändere nichts in Zotero, pushe nichts, erfinde keine Werte. Was du nicht findest, meldest du als fehlend.“
- Mehrere unabhängige Aufträge parallel starten, wenn das Warten sonst Zeit kostet.
- Liefert Sonnet etwas Unklares oder Widersprüchliches, prüft Opus die Stelle selbst statt nachzufragen. Fällt eine Art
  von Auftrag zweimal schlecht aus, macht Opus sie in diesem Thread wieder selbst und meldet es Nils.

## Arbeitsablauf

### Kapitel-Workflow (z. B. „Kapitel 2.3 ist als Nächstes dran“)

Dieser Ablauf verbindet Recherche, Exzerpt und Schreiben. **Nach Schritt 2 und nach Schritt 4 wartest du
auf Nils.** Arbeitet Nils gerade nicht mit (unbeaufsichtigter Lauf), erledigst du Schritt 1–3 und hörst dort auf.

**1. Kapitelplan als Fragen** → `review/plan-<kapitel>.md`
- Lies vorhandene Kapitel, die Gliederung und vorhandene Belege in `evidence/`.
- Formuliere, was das Kapitel leisten soll, als **offene Fragen**, nicht als Aussagen:
  „Wie wirkt sich Oberflächenrauheit auf die Dauerfestigkeit aus, und ab welchem Bereich?“ –
  nicht „Rauheit senkt die Dauerfestigkeit ab Rz 25“. Dein Vorwissen hilft beim Fragen, nie beim Antworten.
- Markiere je Frage: durch vorhandene Belege abgedeckt / teilweise / offen.

**2. Recherche** (nur für offene Fragen) → Ergänzung in `review/plan-<kapitel>.md`
- Suchen in: Google Scholar, Crossref, Semantic Scholar, Verlagsseiten, Normenverzeichnisse, Katalog der
  UB Erlangen-Nürnberg. Bevorzugt: Fachbücher, Normen/Richtlinien (DIN, VDI, FKM), begutachtete Artikel,
  Dissertationen. **Nicht** als Quelle: Wikipedia, Blogs, Foren, Herstellerwerbung, KI-generierte Seiten
  (dürfen höchstens als Suchhinweis dienen).
- **Jede Quelle verifizieren, bevor du sie vorschlägst:** DOI über `https://api.crossref.org/works/<DOI>`
  oder die Verlagsseite abrufen und Titel, Autoren und Jahr abgleichen. Bücher/Normen über Verlags- oder
  Katalogeintrag (ISBN). Was du nicht im Netz bestätigt findest, schlägst du nicht vor.
- Vorher prüfen, ob DOI/ISBN schon in Zotero ist (keine Duplikate).
- Lege jede verifizierte Quelle in Zotero in der Sammlung `_Vorschläge` an (mit DOI/ISBN/URL, **ohne**
  `Citation Key` – den setzt du erst nach Nils' Freigabe) und notiere
  im Plan je Vorschlag: welche Frage sie beantworten soll, warum sie geeignet ist, ob das PDF frei
  verfügbar ist (Open Access) oder Nils es über die Uni beschaffen muss.
- Du legst **keine** Belege aus Abstracts, Suchtreffer-Snippets oder Webseiten an. Belege entstehen nur aus
  dem vollständigen PDF in Zotero.
- PDFs hängst du selbst an (siehe „PDFs selbst beschaffen“), soweit du rankommst.
- **Stopp:** Nils prüft die Vorschläge, beschafft fehlende PDFs und verschiebt die gewünschten in die
  BA-Sammlung (Ablauf siehe „Quellenbeschaffung durch Nils“). Gib ihm dazu eine kurze Liste:
  Titel · DOI/ISBN · Open Access ja/nein · welche Frage sie beantwortet.

**3. Aufnehmen & Exzerpieren** – für jede freigegebene Quelle Phase 0 und Phase 1 (unten).
Belege suchst du entlang der Fragen aus dem Plan. Steht in der Quelle etwas anderes als erwartet, gilt die
Quelle – passe den Plan an, nicht den Beleg.

**4. Schreiben** – Phase 2 und 3 (unten). Gliedere nach dem, was die Belege hergeben. Fragen ohne Beleg
werden zu `\qf{}`, nicht zu Text. **Stopp:** Nils liest den Entwurf.

**5. Verifizieren** – Phase 4 (unten) für das Kapitel.

Am Ende jedes Schritts kurzer Bericht an Nils: was erledigt ist, was offen ist, welche Entscheidung ansteht.

### Zentrales Stand-Doc (seit 12.12.2026, Nils)

Bis zum Ende der Arbeit gibt es **ein** zentrales Claude-Doc mit dem aktuellen Stand: „Durchsicht der ganzen Arbeit:
offene Punkte“ (https://claude.ai/artifact/FApQHfsP6metCHeSsqMvKq). Oben steht nur Offenes (Entscheidung, Aufgabe für Nils,
gegenlesen), Beantwortetes oder Gelöstes kommt sofort nach „Erledigt“, die Stand-Zeile wird bei jeder Änderung aktualisiert.
Einzelne Themen dürfen in eigenen Docs bearbeitet werden (z. B. Varianten für den Einstieg der Einleitung), aber **jeder
Thread trägt Ergebnis und offene Punkte zusätzlich ins zentrale Doc ein** (mit Link aufs Einzel-Doc). Antworten von Nils im
Doc vor dem Arbeiten lesen. `review/todo-nils.md` bleibt als Liste im Repo.

### Nachreich-Liste für Nils (seit 16.11.2026)

Alles, was Nils liefern, entscheiden oder durchführen muss, steht gesammelt in **`review/todo-nils.md`** auf `main`
(Wunsch Nils). Jeder Thread, der eine offene Frage an Nils hat oder auf Material von ihm wartet:
- vorher pullen, dann **nur den eigenen Abschnitt** `## Kapitel N – …` ergänzen oder anlegen; fremde Abschnitte
  nicht umschreiben,
- je Punkt eine Checkbox mit dem Kürzel aus dem Kapitelplan (z. B. `N2`, `E4`), was genau gebraucht wird und wofür,
- Dopplungen mit anderen Kapiteln als Verweis eintragen („siehe Kap. 5, N5“), nicht doppelt,
- beantwortete Punkte abhaken (`[x]`) und die Antwort kurz dahinterschreiben,
- vor dem Arbeiten nachsehen, ob Nils dort schon etwas beantwortet hat.

Umfang (Betreuerin, 23.11.2026; vorher Nils 16./17.11.): 60–80 Seiten **inklusive Abbildungen und Tabellen**, gezählt
vom ersten Wort der Einleitung bis zum letzten Wort vor dem Literaturverzeichnis. **Seit 10.12.2026 (Nils): 60–80 ist nur
ein Vorschlag, harte Obergrenze 100 Seiten.** Kürzen ist erlaubt, aber nicht nötig (nur wo es inhaltlich besser wird). Budget je Kapitel: `review/seitenbudget.md` (Nils, 24.11.). Entwürfe bewusst etwas länger als
das Kapitelziel (etwa +20–40 %, bei 7 S. mindestens 8–9), damit Nils auswählt; Gesamtziel trotzdem im Blick. Richtwerte,
keine harte Grenze je Kapitel. Nicht das Mehrfache schreiben.
**Gliederung ist Orientierung (Nils, 24.11.):** Alles, was noch nicht fertig geschrieben ist, darf sich ändern, auch
grundlegend (Inhaltsverzeichnis, Zuschnitt und Reihenfolge der Kapitel, Seitenbudget). Kein Auftrag zum Umbauen, aber
ausdrücklich erlaubt; größere Umbauten mit kurzer Begründung Nils vorschlagen.

### Absprachen mit der Betreuerin (23.11.2026)

Verbindlich für alle Kapitel-Threads (Details in `Richtlinien-BA.md` §12):
- **Keine Nutzerstudie.** Die Arbeit ist technisch und startet bei null, es gibt keinen Vorher-Zustand zum
  Vergleichen; dass die Umgebung existiert und funktioniert, ist das Ergebnis. Kap. 8 (Evaluation) wird
  entsprechend kürzer. Keine Fragebögen oder Zufriedenheitsmessungen planen.
- **Video** (Videodreh) darf als Ergebnis dienen, aber nur sparsam (ergänzend, nicht als Hauptnachweis).
- **Erweiterbarkeit nicht eigens nachweisen.** Stattdessen als Entwurfsfrage führen („Wie wird die Umgebung
  modular?“), Antwort und Ergebnis ist der Docker-Container. Kein eigener Erweiterbarkeitsversuch in Kap. 8.
- **Anhang:** nur die relevanten Teile der README, nicht die ganze. Der Haupttext ist keine Anleitung; für
  Bedienschritte weiter auf den Anhang verweisen.
- **Web- und GitHub-Quellen** sind erlaubt (siehe unten). Die Betreuerin hat selbst keinen Zugang zur
  Unitree-Entwicklerdoku.
- **Geklärt (Nils, 23.11.):** Tempus (K1) und Aktiv/Passiv (K2) bleiben wie bisher (Defaults in
  `Richtlinien-BA.md` §1). Zotero statt Citavi (K9) ist in Ordnung. Weiter kein „ich“/„wir“, auch nicht beim
  Beschreiben des Videodrehs oder der eigenen Arbeitsschritte („ich habe …“, „wir haben dann …“).

### Websites und GitHub-Repos als Quelle (seit 23.11.2026)

Die Betreuerin erlaubt offizielle Websites (z. B. Unitree-Support, Herstellerseiten, Software-Dokumentationen)
und GitHub-Repos als Quelle, **immer mit Abrufdatum**, bei GitHub zusätzlich mit **Commit-Hash** des zitierten
Stands. Nicht erlaubt bleiben Blogs, Foren, Wikipedia und Werbeseiten. Für wissenschaftliche Aussagen weiter
Paper und Bücher; Websites und Repos für Produkt-, Schnittstellen- und Softwareangaben.
- **Zotero-Eintrag:** Website als „Webseite“ (Autor = Organisation, z. B. Unitree Robotics), GitHub als „Software“
  mit Version = Commit-Hash (kurz, 7–10 Zeichen) und URL auf genau diesen Stand
  (`https://github.com/<owner>/<repo>/tree/<hash>` bzw. `/blob/<hash>/<datei>`). In beiden Fällen
  *Zugriffsdatum* setzen (landet als `urldate` in der `zotero.bib`).
- **Beleggrundlage bleibt ein PDF:** Die Seite bzw. README im abgerufenen Stand als PDF ins Quellen-Repo
  (`pdf/Organisation_Jahr_Kurztitel_JJJJ-MM-TT.pdf`), Link-Anhang per `zot.py link`. Belege daraus wie gewohnt;
  `seite` ist die Seitenzahl des Ausdrucks. GitHub-Dateien kannst du selbst am Commit abrufen
  (`raw.githubusercontent.com/<owner>/<repo>/<hash>/<datei>`) und als PDF ablegen; Seiten, die automatische Abrufe
  blocken (support.unitree.com), speichert Nils im Browser mit „Drucken → als PDF“.
- Abrufdatum und Commit-Hash des PDFs müssen mit dem Zotero-Eintrag übereinstimmen.

### Quellenbeschaffung durch Nils

So bekommt Nils die PDFs – damit du ihm passende Hinweise gibst und danach prüfen kannst, ob alles stimmt.
Nils arbeitet an mehreren PCs **nur im Browser auf zotero.org** (keine Zotero-App, keine Erweiterungen).
Gib deshalb nur Hinweise für die Web-Bibliothek.

**PDF-Ablage (seit 09.11.2026):** Der Zotero-Speicher (300 MB) ist voll. **Neue PDFs kommen ins private
Repo `NilsMeier1812/bachelorarbeit_quellen`** (Ordner `pdf/`, Name `Nachname_Jahr_Kurztitel.pdf`), am
Zotero-Eintrag hängt nur ein Link-Anhang darauf (`python3 scripts/zot.py link <ITEMKEY> pdf/<Datei>.pdf`).
Die älteren PDFs bleiben als Datei im Zotero-Speicher; `zot.py text` liest beide Orte. Das Repo muss privat
bleiben (Urheberrecht) und wird nie in Overleaf eingebunden. In der Cloud-Sitzung den Klon als Nachbarordner
anlegen: `git clone --filter=blob:none https://github.com/NilsMeier1812/bachelorarbeit_quellen ../bachelorarbeit_quellen`.
Markierungen (`zot.py annotations`) gehen nur bei PDFs im Zotero-Speicher.
Im Uni-Netz der FAU sind lizenzierte Verlagsinhalte direkt zugänglich; sonst beim Verlag
„Institutional Login“ → FAU → IdM-Kennung.

**Vorschläge aus `_Vorschläge` (von dir angelegt, Metadaten sind dann schon da):**
1. Nils öffnet die DOI-/Verlagsseite aus deiner Liste und lädt das PDF herunter (Open Access oder über die FAU).
2. Er lädt das PDF auf github.com im Repo `bachelorarbeit_quellen` in den Ordner `pdf/` hoch
   (*Add file* → *Upload files*, max. 25 MB) und sagt dir Bescheid; du legst den Link in Zotero an.
3. Nils verschiebt den Eintrag in die Sammlung „Bachelorarbeit“ = **Freigabe**. Erst dann machst du mit
   Phase 0 weiter. Den Eintrag nicht ein zweites Mal anlegen – das erzeugt Duplikate.

**Quellen, die Nils selbst findet:**
- Am einfachsten: Nils schickt dir DOI, ISBN oder Link. Du prüfst die Metadaten (Crossref/Verlag/Katalog),
  legst den Eintrag per API an – nach seiner Ansage direkt in „Bachelorarbeit“, sonst in `_Vorschläge` –
  und er lädt nur noch das PDF ins Quellen-Repo hoch.
- Oder selbst auf zotero.org: neuen Eintrag per DOI/ISBN (*„Add by Identifier“*) in der Sammlung
  „Bachelorarbeit“ anlegen und das PDF ins Quellen-Repo hochladen.
- Normen legt Nils auf zotero.org von Hand an (Eintragstyp „Norm“) und lädt das PDF ins Quellen-Repo.
- Was die FAU nicht hat: Fernleihe über die UB.

**Was du nach der Freigabe prüfst, bevor du exzerpierst:**
- Hat der Eintrag einen PDF-Anhang? Wenn nicht, `zot.py text` meldet „kein PDF-Anhang“ → Nils Bescheid geben,
  nicht mit Abstract oder Webseite weiterarbeiten.
- Ist es das richtige PDF (Titel/Autoren auf der ersten Seite von `sources-text/<key>.txt` = Zotero-Eintrag)?
  Verlage liefern manchmal Inhaltsverzeichnisse, Supplements oder Vorschauen.
- Metadaten plausibel (Autoren, Jahr, Eintragstyp, bei Kapiteln Herausgeber/Buchtitel)? Fehler meldest du
  Nils, statt sie selbst zu ändern – sie landen 1:1 in der `zotero.bib`.
- Duplikate (gleiche DOI/ISBN zweimal in Zotero)? → Nils fragen, welcher Eintrag bleibt.
- Gescanntes PDF ohne Text → Nils Bescheid geben (OCR, z. B. `ocrmypdf`).

### PDFs selbst beschaffen (seit 09.11.2026)

Du hängst PDFs selbst an Zotero-Einträge (meist in `_Vorschläge`), damit Nils nur noch freigibt.
Nichts verschieben, löschen oder an Metadaten ändern; vorher prüfen, ob am Eintrag schon ein PDF hängt.

**Weg 1 – frei verfügbare PDFs (direkt in der Cloud-Sitzung):**
- Open-Access-Links finden: `https://api.openalex.org/works/doi:<DOI>` → `locations[].pdf_url`
  (kein E-Mail-Parameter nötig). arXiv, Konferenzseiten (z. B. roboticsproceedings.org) und
  Autorenseiten gehen meist per `curl`; ACM, HAL (Bot-Schutz), IEEE und manche Uni-Server blocken.
- Seite 1 prüfen (`pdftotext -l 1`): Titel und Erstautor = Zotero-Eintrag.
- Ablage: PDF nach `../bachelorarbeit_quellen/pdf/` kopieren, committen, auf `main` pushen, dann
  `python3 scripts/zot.py link <ITEMKEY> pdf/<Datei>.pdf --titel "..."`.
- Nur noch historisch (Zotero-Speicher voll): Upload per Web-API (Proxy setzt den Schlüssel): Anhang anlegen
  `POST /users/22350426/items` mit `itemType: attachment, linkMode: imported_file, parentItem: <key>,
  contentType: application/pdf, filename`, dann `POST /items/<anhang>/file` (md5, filename, filesize,
  mtime, Header `If-None-Match: *`). Antwort `{"exists":1}` = Datei liegt schon im Speicher, fertig;
  sonst an die gelieferte URL hochladen (prefix + Datei + suffix) und mit `upload=<uploadKey>` bestätigen.
  Zum Schluss `GET /items/<anhang>/file` und md5 vergleichen.
- **Preprint/Autorenversion statt Verlagsfassung:** im Anhang-Titel kennzeichnen (z. B.
  „Preprint arXiv (nicht Verlagsfassung)“) und Nils sagen – Seitenzahlen weichen oft von der gedruckten
  Fassung ab (wichtig für `seite` in den Belegen).

**Weg 2 – Verlags-PDFs über die FAU (auf Nils' PC `faps-pc`):**
- Voraussetzung auf dem PC: In `~/claude_area` läuft `claude remote-control` (im Terminal, nicht über die
  Desktop-App – die ist dort zu alt). Claude in Chrome muss in Claude Code eingeschaltet sein
  (einmalig `claude` → `/chrome` → standardmäßig aktivieren), **bevor** `remote-control` startet;
  eine laufende Sitzung bekommt Chrome nicht nachträglich.
- Die Sitzung auf dem PC lädt die PDFs mit Chrome über den FAU-Zugang nach
  `~/claude_area/documents` (Nils' Zugangsdaten nie selbst eingeben – fehlt ein Login, Nils fragen).
  Seit 09.11.2026 nicht mehr in den Zotero-Speicher hochladen, sondern ins Quellen-Repo (dafür die PDFs
  über die Cloud-Sitzung bzw. Nils' Browser-Upload ins Repo bringen, dann `zot.py link`). Der Schlüssel liegt auf dem PC in `~/.config/zotero_api_key`
  (Nils' eigener Schlüssel mit Schreibrecht; nie in Chat, Repo oder Logs ausgeben).
- Auf dem PC gibt es dafür `~/claude_area/CLAUDE.md` (Chrome-Kniffe für ACM/IEEE) und das Skript
  `tools/zotero_attach.py` (`--check ITEMKEY` bzw. `ITEMKEY:documents/Datei.pdf`, überspringt Einträge
  mit vorhandenem PDF).
- Läuft keine Remote-Control-Sitzung: Nils um Start bitten (Befehl oben) oder ihm die Liste geben.

Speicher: Zotero kostenlos = 300 MB, voll seit 09.11.2026 → neue PDFs nur noch ins Quellen-Repo.
GitHub empfiehlt Repos unter ca. 1–5 GB; bei großen Mengen Nils auf die Größe hinweisen.

### Phase 0 – Quelle aufnehmen
1. Nils legt die Quelle mit PDF in Zotero an.
2. Du setzt per Zotero-Zugriff im Feld *Extra* `Citation Key: <key>` (vorhandenen Inhalt von *Extra*
   behalten). Schema wie die bestehenden Keys: `NachnameJahr`, großer Anfangsbuchstabe, ASCII
   (ä→ae, ö→oe, ü→ue, ß→ss), bei Kollision Suffix `a`, `b` (`Mueller2021`, `Mueller2021a`). Erstautor,
   bei Normen das Kürzel (`DIN743Teil1`), bei Institutionen ein Kurzname (`Acatech2020`).
   Einen schon zitierten Key nie ändern. Der Key hängt nur an der Zeile in *Extra*, nicht an Autor/Jahr:
   Korrigiert Nils später Metadaten, bleibt der Key gleich. `zotero-map.json` ordnet jeden Key dem
   unveränderlichen Zotero-Item-Key zu; `check.py` meldet umbenannte, verschwundene und doppelte Keys.
3. `python3 scripts/zot.py bib` → aktualisiert `zotero-map.json` und meldet Keys, die in `zotero.bib`
   noch fehlen. Dann Nils bitten: in Overleaf `zotero.bib` → *Aktualisieren* und auf GitHub pushen
   (sonst kompiliert der Text mit dem neuen Key nicht).
4. `python3 scripts/zot.py text <key>` → erzeugt `sources-text/<key>.txt`.
   Meldet das Skript „kaum Text“, ist das PDF gescannt → Nils Bescheid geben (OCR nötig).

### Phase 1 – Exzerpieren
- **Hat Nils das PDF im Zotero-Reader auf zotero.org markiert:** `python3 scripts/zot.py annotations <key>` übernimmt die
  Markierungen als Belege (`quelle: annotation`). Du ergänzt nur `kernaussage`.
- **Sonst:** Du liest `sources-text/<key>.txt` und legst Belege an (`quelle: exzerpt`).
  Nur Stellen, die für die Arbeit relevant sind. Ein Beleg = 1–3 Sätze, wörtlich, inkl. Originalschreibweise.
  Die `kernaussage` fasst **nur** zusammen, was im Zitat steht.
- Danach `python3 scripts/check.py` – jedes Zitat muss auf der angegebenen Seite gefunden werden.

### Phase 2 – Schreiben
1. Erst passende Belege suchen (`grep -ri "begriff" evidence/`), dann formulieren.
2. Jede Aussage bekommt Zitat + `\ev{}`. Fehlt ein Beleg: `\qf{}`. Nicht ausweichen auf Eigenwissen.
   Erster Satz jedes Kapitels/Abschnitts: ein normaler, guter Satz, der in den Textfluss passt und grob sagt, worum
   es geht. Nicht länger oder besonders, muss nicht alles zusammenfassen. Nie „Im folgenden Kapitel geht es um …“,
   nie erzwingen (Nils, 24.11., präzisiert 30.11.; `Richtlinien-BA.md` §4.2).
   Keine Semikolons und keine Gedankenstriche im Fließtext, stattdessen zwei Sätze, Komma oder Doppelpunkt
   (Nils, 24.11.; `Richtlinien-BA.md` §4.3, §12). Bis-Strich in Bereichen (3–5 S.) bleibt.
   Keine schwer lesbaren Schachtelsätze, der erste Satz eines Kapitels/Abschnitts bleibt einfach, lieber weniger
   Information als unlesbar (Nils, 30.11.; `Richtlinien-BA.md` §4.7).
3. Liste am Ende auf, welche `\qf{}`/`\pruefen{}` du gesetzt hast und welche Literatur fehlen könnte
   (als Suchhinweis für Nils, **nicht** als konkrete Quellenangabe).

### Phase 3 – Mechanisch prüfen
`python3 scripts/check.py` prüft:
- jeder `\cite`-Key ist freigegeben (`zotero-map.json`), jedes Zitat hat direkt dahinter ein `\ev{}`,
- jede Beleg-ID existiert und gehört zu einer der zitierten Quellen,
- Seitenangabe im Zitat passt zur Seite des Belegs,
- jedes Belegzitat steht wörtlich (bzw. fast wörtlich) auf der angegebenen Seite im PDF-Text; eine
  veränderte Zahl oder Verneinung ist immer ein Fehler,
- offene `\qf{}`/`\pruefen{}`.

### Phase 4 – Inhaltlich verifizieren (separater Agent)
Die Skripte prüfen, *dass* ein Beleg existiert, nicht *ob* der Satz ihn korrekt wiedergibt.
1. `python3 scripts/check.py --pairs review/pairs.jsonl [--file Kapitel/xyz.tex]`
2. Einen **neuen Subagenten** starten, der den Text nicht geschrieben hat, mit dem Verifier-Prompt unten.
   Er bekommt nur `review/pairs.jsonl` und darf nichts ändern.
3. Ergebnis nach `review/verifikation-<kapitel>-<datum>.md`. Korrekturen nur nach Rücksprache mit Nils.

## Konventionen

### Belegdatei `evidence/<citekey>.yaml`
```yaml
citekey: Mueller2021
zotero_key: X7K2P9QA           # aus zotero-map.json, ändert sich nie
belege:
  - id: Mueller2021.01         # <citekey>.<laufende Nummer>, nie neu vergeben
    seite: "34"                # gedruckte Seitenzahl (Label), als String
    zitat: "Wörtlicher Text aus der Quelle."
    kernaussage: "Was das Zitat aussagt – nicht mehr."
    quelle: exzerpt            # exzerpt | annotation
    kommentar: "optional"
```
IDs werden nie umnummeriert oder wiederverwendet. Ein falscher Beleg wird korrigiert oder mit
`verworfen: true` markiert, nicht gelöscht, solange er im Text vorkommt.

### LaTeX
- Präambel: `\input{ba-makros}` (in `main.tex` schon eingebunden). biblatex `iso-numeric` (DIN ISO 690).
- Zitieren: `\cite{key}\ev{key.03}` – vor dem Satzpunkt, für einen ganzen Absatz nach dem Punkt
  (Richtlinien-BA §7.2). Die Seite steht im Beleg; im Text ist sie laut Richtlinien nicht nötig.
  Optional sichtbar: `\cite[S.~34]{key}\ev{key.03}` – dann prüft `check.py`, dass sie zum Beleg passt.
- **Zitierweise im PDF (Betreuerin, 08.12.2026):** Satzquelle vor dem Punkt, Absatzquelle einmal hinter dem letzten
  Punkt, wenn der Absatz nur eine Quelle hat. Bei direkt aufeinanderfolgenden Sätzen mit derselben Quelle nur beim letzten.
  Beim Schreiben weiter **jeden Satz** mit `\cite{key}\ev{key.NN}` belegen. Danach `python3 scripts/zitierweise.py --fix`:
  Es macht verdeckte Satzbelege zu `\icite{key}\ev{…}` (im PDF unsichtbar, für `check.py` ein normaler Beleg) und setzt
  `\acite{key}` (Absatzquelle, ohne `\ev`). Neue Sätze in so einem Absatz einfach mit `\cite` schreiben und das Skript
  erneut laufen lassen. `check.py` meldet `\icite` ohne sichtbaren Vermerk als Fehler. Vor `\cite` darf ein normales
  Leerzeichen stehen, `ba-makros.tex` verhindert den Umbruch davor. Details: `Richtlinien-BA.md` §7.2.
- Mehrere Quellen in getrennten Klammern (Richtlinien K4): `\cite{a}\ev{a.01} \cite{b}\ev{b.04}`.
- Reine Verweise ohne Sachaussage (Abbildungsquelle, „vgl. weiterführend“): `\ev{*}` – wird gelistet.
- **Kennungen A, V, F, K nur per Makro (Nils, 08.12.2026):** Anforderungen, Versuche und Forschungsfragen nie als
  „A5“, „V7“, „F2“ tippen, sondern `\anf{schutz}`, `\vers{nothalt}`, `\frage{abbildungsguete}`. Kennzahlen
  tragen keine Nummer mehr, sie werden im Text mit ihrem Namen genannt (Nils, 09.12.2026, K-Kennungen gestrichen). Schlüssel, Stichworte und Reihenfolge stehen nur in `ba-makros.tex` (`\baKennDef`), die
  Reihenfolge vergibt die Nummern lückenlos. Fällt ein Versuch weg, nur seine Zeile dort löschen, alle Verweise
  nummerieren sich beim Bauen neu. Das Makro setzt beim ersten Vorkommen je Abschnitt (x.y) „A5 (Schutz)“, danach „A5“.
  `\anf[k]{…}` in Klammern („(A5: Schutz)“), `\anf*{…}` nur Nummer (Pflicht in Tabellen, Captions, `\pruefen`, Bereichen
  „\anf*{aufgaben} bis \anf*{kapselung}“ und wo der Satz das Thema schon nennt), `\anf+{…}` immer mit Stichwort (Tabellen),
  `\anfsw{…}` nur das Stichwort. `\bastichwortefalse` schaltet alle Stichworte ab. Messskripte und Rohdaten tragen die
  alten V-Nummern (v4_, v7_, v8_ = neu V3, V4, V5). `check.py`, `stil.py` und `lesefassung.py` lösen die Makros wie LaTeX auf.
- **Anhänge nur per Schlüssel (Nils, 08.12.2026):** nie „Anhang~\ref{…}“ oder „Anhang B“ tippen, sondern `\anh{schluessel}`
  („Anhang B.2“) bzw. `\anh*{schluessel}` (nur „B.2“). Im Anhang steht `\label{anh:schluessel}`, jeder Schlüssel ist in
  `ba-makros.tex` mit `\baAnhDef{schluessel}{Kurztitel}` angemeldet (auch geplante Anhänge aus `review/anhang-liste.md`).
  Fehlt der Anhang noch, steht im PDF orange „[Anhang fehlt: Kurztitel]“, `check.py` listet die Stelle unter „offen“.
  Reihenfolge und Lage der Anhänge sind frei, alle Verweise ordnen sich beim Bauen neu zu.
- `\qf{...}` = Quelle fehlt, `\pruefen{...}` = Nils muss etwas klären/liefern. Beide müssen vor
  Abgabe auf 0 sein.

### Messrohdaten im Repo (seit 08.12.2026, Nils)

Overleaf übernimmt bei einem GitHub-Pull nur etwa 300 geänderte Dateien. Größere Commits kommen nur teilweise an,
Overleaf bricht ab und legt einen Branch `overleaf-<datum>` an (zweimal am 08.12. passiert).
- **Neue Rohdaten nur als Zip, eine Datei je Messung** (z. B. `Daten/kap8/v7_wiederholbarkeit_2026-12-08.zip`), nicht als
  Hunderte Einzeldateien. Was LaTeX einliest (Plot-CSVs, kleine Tabellen) bleibt als einzelne Datei.
- Ein Commit auf `main` ändert deutlich unter 300 Dateien (Richtwert höchstens 200).
- Seit 08.12. liegen alle bisherigen Rohdaten-Ordner unter `Daten/kap8/` als Zip (`<ordner>.zip`, Inhalt unverändert,
  Hinweise in `Daten/kap8/README.md`). Nils hat das Overleaf-Projekt danach neu aus GitHub angelegt.
- Taucht trotzdem ein Branch `overleaf-<datum>` auf: per Diff prüfen, ob er echte Änderungen von Nils enthält
  (gegen den letzten Stand, den Overleaf vollständig hatte). Enthält er nur den unvollständigen Import, `git merge -s ours`.

### Grafiken, Diagramme, Tabellen (einheitlicher Stil, seit 09.11.2026)

Alle Darstellungsobjekte nutzen `ba-grafik.tex` (in `main.tex` nach `FAPSGruen` eingebunden). Farben,
Linienstärken und Schrift **nur dort** ändern, nie in einzelnen Grafiken. Muster: `Bilder/tikz/ik-vorwaerts-invers.tex`.
Inhaltliche Regeln (Caption, Platzierung, Quellen) stehen in `Richtlinien-BA.md` §6.
**Die FAPS-Vorlage bleibt unangetastet:** Captions (Format, Position, Verzeichnisse), Überschriften, Nummerierung und
Layout kommen weiter aus `main.tex`. `ba-grafik.tex` definiert nur Farben, Stile und Befehle, die erst wirken, wenn
eine Grafik oder Tabelle sie ausdrücklich nutzt – nie `\captionsetup`, Abstände oder Verzeichnisse darin ändern.

- **Eigene Grafik vor fremder.** Skizzen, Ablauf-/Blockdiagramme und Diagramme selbst bauen (TikZ/pgfplots).
  Fremde Bilder nur, wenn nicht nachbaubar (Fotos, Messergebnisse aus Papern) – dann mit `\cite{}\ev{*}` in der Caption.
- **Quellenangabe in der Caption:** eigene Darstellung ohne Angabe; nachgebaut/vereinfacht
  „in Anlehnung an \cite{key}\ev{*}“; übernommen `\cite{key}\ev{*}`. Auch dafür nur Quellen aus `zotero-map.json`
  (keine Blogs als Vorlage – passende Abbildung in einer freigegebenen Quelle suchen, Abb.-Nr. und Seite als
  Kommentar in die .tex-Datei der Grafik). Sachaussagen im Caption-Text brauchen wie im Fließtext einen echten Beleg.
- **Ablage:** TikZ-Grafiken als eigene Datei `Bilder/tikz/<name>.tex` (einbinden mit `\input`), Plotdaten als
  CSV in `Daten/`, fertige PDFs/Fotos in `Bilder/`. Dateinamen klein, mit Bindestrich.
- **TikZ:** `\begin{tikzpicture}[ba]` und die Stile `ba glied`, `ba gelenk`, `ba basis`, `ba endeffektor`,
  `ba winkel`, `ba hilfslinie`, `ba pfeil`, `ba block`, `ba block hervor`, `ba gruppe`, `ba gesucht`,
  `ba trenner`, `ba teiltitel`. **Nie skalieren** (`\resizebox`, `scale=`), sonst passt die Schrift nicht mehr;
  stattdessen Koordinaten ändern. Breite höchstens `\textwidth` (16 cm).
- **Farben:** `baGruen` (Reihe 1, Hauptfarbe), `baBlau`, `baGrau`, `baHellblau` (Reihen 2–4), `baAkzent` (Orange)
  nur für Hervorhebung (gesucht, Grenzwert, kritisch), `baHellgrau` für Gitter/Hilfslinien. Flächen nur füllen,
  wenn die Farbe Bedeutung trägt; Bedeutung nie allein über Farbe (zusätzlich Text, Marker oder Linienart).
- **Diagramme:** pgfplots mit `\begin{axis}[ba plot, xlabel={Zeit in s}, ylabel={…}]`. Achsen „Größe in Einheit“,
  Dezimalkomma (macht der Stil), Rahmen, Legende im Diagramm. Daten aus CSV (`\addplot table[col sep=comma]`).
  Python nur, wenn pgfplots ungeeignet ist (sehr viele Punkte, Heatmap, 3D): `scripts/ba_plotstil.py`
  (`stil()`, `groesse()`, `speichern()`), PDF ohne Skalierung einbinden. Messwerte nie erfinden (Regel 5).
- **Tabellen:** Stil je nach Inhalt wählen, was übersichtlicher ist (Nils, 09.11.2026):
  **Gitter** (Standard für Text- und Vergleichstabellen): `|L|L|…|`, `\hline` nach jeder Zeile, Kopfzeile mit
  `\tabkopfzeile` (hellgrün) und `\tabkopf{}`. **Schlicht** (reine Zahlen-/Messwerttabellen): booktabs
  `\toprule`/`\midrule`/`\bottomrule`, keine senkrechten Linien. Innerhalb einer Tabelle nie mischen.
  Auf Textbreite mit `tabularx` und den Spalten `L` (linksbündig) bzw. `C`; `\tabstil` als erste Zeile in der
  `table`-Umgebung setzt Schrift `\small`, graue Linien und Zeilenabstand (wirkt nur in dieser Tabelle). Mehrseitig: `xltabular` mit `\endhead`. Caption über der Tabelle.
- **Nie ohne Textbezug (Nils, 09.11.2026):** Jede Tabelle und Abbildung wird im Fließtext vor ihr mit `\ref{}` eingeführt und
  danach im Text erläutert (z. B. Zeilen einer Tabelle beim Besprechen ansprechen). Die `table`/`figure`-Umgebung
  steht direkt nach dem Absatz mit dem ersten Verweis.
- **Feste Platzierung (Nils, 16.12.2026):** Alle Abbildungen und Tabellen stehen mit `[H]` (Paket `float`) genau dort, wo sie im Code stehen. LaTeX verschiebt nichts selbst, die Lage wird bewusst gewählt (Objekt oder Absätze im Code verschieben, nie mitten in einen Satz). Entsteht Weißraum, Absätze vor/hinter das Objekt ziehen, solange der Bezug sinnvoll bleibt.
- **Verweisregel (Nils, 16.12.2026):** Höchstens eine Abbildung/Tabelle je Seite, Ausnahme kleine Objekte mit genug Text dazwischen (Regel nicht mehr global erzwungen, kein automatisches Verschieben, Nils will nur Warnungen). Verweis zuerst, Objekt höchstens eine Seite später, oder Objekt zuerst und Verweis direkt danach (höchstens 5 Textzeilen). Prüfen: `python3 scripts/abbildungen.py --reihenfolge` (nach `build.py`). Sichtprüfung: `\baverweisetrue` in `ba-makros.tex` färbt jeden Verweis orange (gleicher Text, gleiche Länge, Umbruch wie in der Endfassung), vor der Abgabe `\baverweisefalse`.
- **Nie hinter den erläuternden Text (Nils, 01.12.2026, am 16.12. ersetzt durch die Verweisregel oben, kein `\FloatBarrier` mehr nach Objekten, wegen Weißraum; `\baOhneSperre` vor einem `\section` lässt Objekte dort ausnahmsweise über den Abschnittsanfang):** Früher stand direkt nach jedem `\end{figure}`/`\end{table}`
  `\FloatBarrier % Gleitobjekt vor dem erläuternden Text halten (Nils, 01.12.)`. Nach dem Bauen
  `python3 scripts/abbildungen.py --reihenfolge` (jedes Objekt nach seinem ersten Verweis, höchstens eine Seite später).
- **Teilbilder** mit „a) …“, „b) …“ unter dem jeweiligen Teil (`ba teiltitel`), getrennt durch `ba trenner`.
- Vor „fertig“: kompilieren und die Grafik im PDF ansehen (überlappende Beschriftungen, Overfull-Boxen):
  `python3 scripts/build.py`, dann `python3 scripts/abbildungen.py --kapitel N` und die Bilder ansehen.
- **Layout-Regeln (Nils, 02.12.2026):** Abstände, Zentrierung, gleiche Größen und Überlappungen nach `Richtlinien-BA.md` §6.6.
  Nach jeder Änderung an einer Grafik `python3 scripts/grafikcheck.py --label fig:<name>`: 0 FEHLER ist Pflicht, jede
  WARNUNG am markierten Bild (`../ba-build/grafikcheck/`) ansehen und beheben oder bewusst lassen (Grund nennen).

## Verifier-Prompt (für den Subagenten, wörtlich übernehmen)

> Du prüfst Sätze einer Bachelorarbeit gegen ihre Belege. Du hast keinen Anteil am Text.
> Lies `review/pairs.jsonl`. Jede Zeile enthält einen Satz und die zugeordneten Belegzitate.
> Bewerte **nur anhand der Zitate**, nicht anhand deines Wissens, ob der Satz gedeckt ist:
> - **gedeckt** – jede Aussage des Satzes steht so in den Zitaten,
> - **teilweise** – Kern stimmt, aber etwas ist verallgemeinert, verschärft, eine Einschränkung fehlt,
>   eine Zahl/Einheit weicht ab oder ein Teil des Satzes ist nicht belegt,
> - **nicht gedeckt** – das Zitat stützt die Aussage nicht oder widerspricht ihr.
> Ob die Aussage „stimmt“, ist irrelevant – nur ob sie belegt ist.
> Ausgabe als Markdown-Tabelle: Datei:Zeile | Bewertung | Begründung (1 Satz) | Vorschlag.
> Liste „gedeckt“ nur als Anzahl, Details nur für „teilweise“ und „nicht gedeckt“. Ändere keine Dateien.

## Befehle

```bash
bash scripts/setup.sh                        # Sitzungsstart: Pakete, Quellen-Repo, zot.py bib/text, G1 BA-Stable
pip install -r requirements.txt              # macht setup.sh mit
python3 scripts/zot.py bib                   # zotero-map.json aus Zotero, Abgleich mit zotero.bib
python3 scripts/zot.py text [key ...]        # PDF-Text mit Seitenmarkern (--force zum Neuerzeugen)
python3 scripts/zot.py link <ITEMKEY> pdf/<Datei>.pdf   # Link-Anhang aufs Quellen-Repo in Zotero
python3 scripts/zot.py annotations <key>     # Zotero-Markierungen -> evidence/<key>.yaml
python3 scripts/check.py                     # alles prüfen
python3 scripts/check.py --pairs review/pairs.jsonl --file Kapitel/02_Humanoide_G1.tex
python3 scripts/stil.py [--file …] [--summe]  # Stilfunde einzeln (in check.py nur als Summe)
python3 scripts/codebezug.py [--ziel <hash> [--fix]]   # % DB:-Fundstellen gegen G1 BA-Stable
python3 scripts/build.py [--kapitel N] [--ablage kapN] # bauen, Seiten je Kapitel, Kapitel-PDF
python3 scripts/abbildungen.py --kapitel N    # Abbildungen als Bild aus dem 12pt-PDF
python3 scripts/grafikcheck.py --kapitel N    # Grafik-Layout prüfen, Markierungen in ../ba-build/grafikcheck/
python3 scripts/lesefassung.py Kapitel/x.tex [--diff export.md]  # Lesefassung bzw. Korrekturen zurückholen
python3 scripts/schluss.py [floats|rand|abstaende|gliederung|abk|begriffe|quellen]  # Schlussprüfung (nach build.py)
```
