# Versuchsstudie: eigener Arm-Planer am Tisch (headless)

Stand: 26.11.2026, Code-Stand `main` 6a40e47 (Planer `g1pilot/manipulation/arm_planner.py` und `arm_geometry.py` **unverändert**).
Realer Roboterpfad nicht berührt. Alle Läufe headless in der Cloud (4 Kerne), keine Code-Änderung im Repo.

## Kurzfassung

| Frage | Ergebnis |
|---|---|
| Fährt der Planer am Tisch zuverlässig? | Ja. In 83 gültigen Fahrten x 3 Wiederholungen keine einzige Bahn, die unterwegs Tisch oder Kiste berührt (exakt nachgemessen und in der MuJoCo-Physik nachgefahren). Kleinster echter Abstand in der Bahnmitte 27 mm, typisch 55 bis 60 mm. |
| Planen um die Tischkante (oben <-> unter die Kante) | Funktioniert: 36/36 Läufe, die Hand geht in einem Bogen vor der Kante herum (Umweg-Faktor ca. 3), Planzeit median 0,55 s. |
| Planen um/über eine Kiste auf dem Tisch | 12 cm hohe Kiste: 18/18 (Bogen über die Kiste). 35 cm hohe Kiste: 15/15 gültige Läufe, aber sehr großer Bogen (TCP bis 32 cm über die Kiste, Fahrt bis 16 s), Planzeit am Budget (2,3 bis 2,6 s). |
| **Hand auf den Tisch legen** | **Mit dem heutigen Code nicht möglich, wenn die Hand wirklich aufliegt.** Eine echt aufliegende Hand (exakt 0 bis -1 mm) ist im Kugelmodell 21 bis 24 mm "im Tisch" und wird als `goal_in_collision` abgelehnt (Grenze 20 mm). Alle 30 solchen Fälle: abgelehnt. Was der Planer "Hand auf dem Tisch" nennt, schwebt in Wirklichkeit ca. 2 cm über der Platte. (Befund 1) |
| Kleine Bewegungen auf/an der Platte | Hand 1 cm über der Platte <-> auflegen (nur 1 cm senkrecht): **0/3 in beiden Richtungen** (`no_path_found` nach 2,3 s). Ursache gefunden, Abhilfe im Versuch geprüft: dann 83/83 Fälle 3/3. (Befund 2) |
| Planungszeit | Median 0,20 s, 90 % unter 1,9 s, max. 2,64 s (Budget 2,5 s CPU). Gerade/einfache Bahnen 0,02 bis 0,3 s, RRT-Fälle 1,4 bis 2,6 s. |
| Pfadqualität | Freie Fahrten fast gerade (Umweg 1,16 median). Weglänge über Wiederholungen stabil (Streuung median 0 %, max 16 % bei RRT-Fällen). Ohne Fix 3 Läufe mit ungeglätteter RRT-Bahn (`rrt`), mit Fix keine mehr. |

## Aufbau

**Planer:** derselbe Aufruf wie im Planer-Prozess (`plan_arms` mit Kugelmodell, exakter Mesh-Selbstkollision über coal, Lauf-Pose als Rückfall, Default-Parameter: Abstand 5 cm, min. 1,5 cm, Trichter 15 cm, Budget 2,5 s CPU). Linker Arm, rechter Arm in Lauf-Pose.

**Szenen (Becken-Frame, wie Arbeitsplatz 1):** Tisch mit 4 cm Platte, Oberkante 2 cm über dem Becken (≈ 81 cm über Boden), Vorderkante 25 cm vor dem Becken, 70 x 120 cm, vier Beine. Dazu zwei Szenen mit einer Kiste (9 x 23 cm Grundfläche) auf dem Tisch, 12 cm bzw. 35 cm hoch, zwischen zwei Ablagestellen.

**Unabhängige Prüfung (MuJoCo, Modell der Sim `g1_29dof_inspire_ftp.xml`):**
1. *Exakter Abstand* aller Kollisions-Geometrien von Arm/Hand/Fingern zu Tisch/Kiste entlang der Bahn (`mj_geomDistance`, stimmt mit coal/Pinocchio auf 0,0 mm überein; URDF und MJCF stimmen ebenfalls auf 0,00 mm überein).
2. *Physik-Nachfahrt*: Becken fest (wie HOLD_BASE der Sim), Arm mit den Sim-Gains des arm_controller (kp 150/kd 12, Handgelenk 40/4, dq-Soll 0, Schwerkraft-Feedforward am Soll, 250 Hz), Kontakte und Kräfte Arm/Hand <-> Tisch/Kiste je Phase (Start / Mitte / Ziel; "Mitte" = TCP mehr als 15 cm von Start und Ziel).

Was **nicht** lief: der komplette ROS-Stack (arm_controller-Prozess mit Laufzeit-Gate, Planer-Prozess über Topics). Der Planer-Aufruf ist identisch; das Laufzeit-Gate wurde aus dem Code bewertet (siehe Befund 1). Keine Repo-Tests gelaufen, weil nichts geändert wurde.

**Zielposen** (per IK, Hand flach mit der Orientierung der gespeicherten Pose "über Tisch"; Kontakt-Posen über den *exakten* Abstand bestimmt, so wie eine in Wirklichkeit aufliegende Hand):

![Szene](bilder/szene_2.png)

**Ablauf:** jede Tisch-Pose -> jede andere (9 x 8 = 72 Fälle) plus je 6 Fälle in den Kisten-Szenen = 84 Fälle, je 3 Wiederholungen (der RRT ist zufällig). Ein Fall (Start "über vorne" in der 35-cm-Szene) ist ungültig, weil diese Start-Pose 56 mm in der hohen Kiste steckt (Fehler im Versuchsplan, nicht im Planer); er ist unten ausgeklammert.

Drei Durchläufe:

| Durchlauf | Was | Zweck |
|---|---|---|
| A Original | unveränderter Planer, nur Fälle mit Kontakt-Zielen/-Starts, 1 Wdh. | Zeigt Befund 1 |
| B Toleranz 40 mm | Ziel-Grenze "tiefer als 20 mm im Objekt" **nur im Versuchsprozess** auf 40 mm gesetzt, alle 84 Fälle, 3 Wdh., mit Physik | Hauptmessung: wie gut plant er, wenn das Ziel angenommen wird |
| C wie B + Fix-Idee | zusätzlich Befund-2-Abhilfe **nur im Versuchsprozess** | Prüft den Fix-Vorschlag |

## Befund 1: "Hand auf den Tisch legen" wird abgelehnt bzw. findet 2 cm über dem Tisch statt

Das Kugelmodell der Hand (Kugeln bis 22 mm Radius um die Mesh-Punkte, siehe PR #47) steht nach unten über die echte Hand hinaus. Liegt die Hand wirklich auf (exakter Abstand 0 mm), sind die Kugeln 21 bis 24 mm "im Tisch":

| Pose | exakt (echte Geometrie) | Kugelmodell | Differenz |
|---|---:|---:|---:|
| über dem Tisch (alle Höhen) | | | 22,6 mm |
| Hand 1 cm über Platte | 9,0 mm | -13,5 mm | 22,6 mm |
| Hand liegt auf | -1,0 mm | -23,5 mm | 22,6 mm |
| Hand 3 mm angedrückt | -4,0 mm | -26,5 mm | 22,6 mm |

Abhängig von der Neigung der Hand (Hand exakt aufgelegt):

| Neigung | exakt [mm] | Kugelmodell [mm] | Teil | Planer-Urteil (Grenze -20 mm) |
|---|---:|---:|---|---|
| - +0 Grad | -1.0 | -23.5 | left_little_2 | **goal_in_collision** |
| roll +15 Grad | -0.9 | -22.2 | left_little_2 | **goal_in_collision** |
| roll -15 Grad | -0.3 | -21.9 | left_base_link | **goal_in_collision** |
| roll +30 Grad | -0.9 | -20.8 | left_little_2 | **goal_in_collision** |
| pitch +15 Grad | -0.2 | -11.1 | left_little_2 | Ziel erlaubt |
| pitch -15 Grad | -0.1 | -24.1 | left_wrist_yaw_link | **goal_in_collision** |
| pitch +30 Grad | -0.9 | -10.4 | left_little_2 | Ziel erlaubt |
| yaw +30 Grad | -0.0 | -22.6 | left_little_2 | **goal_in_collision** |
| yaw -30 Grad | -0.6 | -23.4 | left_little_2 | **goal_in_collision** |

Folgen:
1. **Planer:** `_plan_arms` lehnt ein Ziel ab, wenn eine Kugel mehr als 20 mm im Objekt steckt (`fe[1].min() < -0.02`). Durchlauf A: **alle 30 Fälle mit echt aufliegender Ziel-Hand -> `goal_in_collision`** (0,00 s). Fahrten *weg* vom Tisch (Start aufgelegt) gehen, weil nur das Ziel geprüft wird. Nur bei nach vorn gekippter Hand (pitch +15/+30°) liegt die Kugel-Differenz bei ~10 mm und das Ziel wird angenommen.
2. **Laufzeit-Gate im arm_controller** (aus dem Code, nicht laufend geprüft): `gate_hand_floor = 0.0` gilt auf Kugelniveau. Beim Joggen mit Controller/Marker hält das Gate die Hand also bei Kugelabstand 0 an, das sind **real 1 bis 2,4 cm über der Platte**. In der Sim mit aktivem Umgebungs-Gate kann man die Hand daher gar nicht wirklich ablegen; eine per Teach-in gespeicherte "aufgelegte" Pose schwebt. Deshalb fällt Befund 1 im Alltag kaum auf (die gespeicherten Posen werden nie tiefer als -20 mm), und deshalb bestehen auch `test_arm_planner` und V6 (ihre "Hand auf Tisch"-Ziele sind über das Kugelmodell bestimmt: Kugel 0 mm = exakt +21 mm).
3. Auf dem echten Roboter, wo die Hand z. B. bei abgeschaltetem Gate, durch Nachgeben der Gelenke oder durch eine etwas tiefer liegende reale Platte tatsächlich aufliegt, wird die gemessene Start-Pose angenommen, ein Ziel aber, das wirklich aufliegt, abgelehnt.

**Fix-Vorschlag (noch nicht umgesetzt, wartet auf dein OK):**
- (a) Klein und sicher: Ziel-Grenze an den bekannten Kugel-Überstand koppeln, z. B. `goal_max_depth = 0.035` als Parameter statt der festen 0,02 (Durchlauf B zeigt: mit 40 mm plant er alle Kontakt-Ziele sauber, ohne dass irgendeine Bahn unterwegs etwas berührt).
- (b) Besser, etwas mehr Arbeit: für die Hand-Kugeln gegen die Umgebung einen "Überstand je Kugel" (Abstand Kugeloberfläche -> Mesh in Richtung der Normalen, beim Aufbau berechenbar) abziehen bzw. am Ziel-Ende des Trichters die exakte coal-Distanz der Hand zum Tisch verwenden. Dann stimmen Planer, Gate und Wirklichkeit bei "aufgelegt" überein, und `gate_hand_floor = 0` bedeutet tatsächlich Berühren.
- Für (b) gehört dann `gate_hand_floor` neu bewertet (heute schützt der 2-cm-Puffer unbeabsichtigt vor hartem Aufsetzen; in der Physik-Nachfahrt waren die Aufsetzkräfte mit echtem Kontakt aber klein, max. 4,2 N am Ziel).

## Befund 2: 1 cm absenken / anheben direkt auf der Platte scheitert

Hand 1 cm über der Platte -> Hand auflegen (an derselben Stelle, 1 cm senkrecht) und zurück: **0/3 bzw. 0/3, `no_path_found` nach 2,0 bis 2,3 s**. Auch "aufgelegt <-> angedrückt" (9 cm seitlich auf der Platte) klappte nur 2/3.

Ursache (`_Problem.requirement`): Jede Kugel bekommt als Untergrenze den Wert des *näheren* Endes (Start oder Ziel). Bewegt sich die Hand aus dem Startkontakt (Kugel -13,5 mm) 1 cm tiefer zum Ziel (-23,5 mm), ist sie bis zur Hälfte "näher am Start" und muss dort -13,5 mm einhalten, ist aber schon bei -18,5 mm: 5 mm Verletzung > Toleranz 4 mm. Allgemein scheitert jede Bewegung, bei der sich die Eindringtiefe zwischen Start und Ziel um mehr als ~8 mm ändert und die nicht zuerst abhebt. Nach Befund 1 (22 mm Überstand) betrifft das praktisch jedes "ablegen aus kurzer Höhe".

**Fix-Vorschlag (im Versuch geprüft, nicht im Repo):** Ist eine Kugel nahe an *beiden* Enden (beide Abstände < `relax_radius`), gilt als Untergrenze der kleinere der beiden End-Werte statt Umschalten in der Mitte (ca. 3 Zeilen in `requirement`). Eleganter wäre ein lineares Überblenden der beiden Werte nach Abstand; das min ist stückweise konstant und stört den Gradienten nicht. Ergebnis Durchlauf C gegenüber B:

| Fall | B: Erfolg, Ergebnis | C (mit Fix): Erfolg, Ergebnis | C: Planzeit median [s] |
|---|---|---|---:|
| schwebend_1cm -> aufgelegt (tisch) | 0/3 no_path_found | 3/3 direct | 0.01 |
| aufgelegt -> schwebend_1cm (tisch) | 0/3 no_path_found | 3/3 direct | 0.02 |
| aufgelegt -> angedrueckt (tisch) | 2/3 no_path_found/rrt/rrt_optimized | 3/3 optimized | 0.06 |
| angedrueckt -> aufgelegt (tisch) | 2/3 no_path_found/rrt_optimized | 3/3 optimized | 0.08 |
| angedrueckt -> lauf (tisch) | 3/3 rrt_optimized/rrt_optimized_reduced | 3/3 optimized | 0.64 |
| lauf -> innen (kiste_niedrig) | 3/3 rrt/rrt_optimized/rrt_optimized_reduced | 3/3 rrt_optimized_reduced | 2.53 |
| lauf -> innen (kiste_hoch) | 3/3 rrt/rrt_optimized/rrt_optimized_reduced | 3/3 rrt_optimized_reduced | 2.65 |
| **alle 83 gültigen Fälle** | 241/249 Läufe | **249/249 Läufe** | 0,14 (B: 0,20) |

Keine Verschlechterung: der kleinste echte Abstand in der Bahnmitte stieg von 27 auf 37 mm (die drei Fälle, die vorher eine ungeglättete RRT-Bahn lieferten, werden jetzt optimiert), Planzeit median 0,20 -> 0,14 s.

## Hauptmessung (Durchlauf B, Toleranz 40 mm)

### Erfolg, Abstand, Zeit, Umweg je Kategorie

| Kategorie | Faelle | Erfolg (Laeufe) | Planzeit Median / max [s] | exakter Mindestabstand Mitte: min [mm] | Eindringen unterwegs | Umweg-Faktor Median (max) | Dauer Median [s] |
|---|---:|---:|---|---:|---:|---|---:|
| frei / ueber Tisch | 16 | 48/48 | 0.07 / 0.31 | 57.9 | 0 | 1.16 (1.68) | 2.9 |
| 1 cm ueber Tisch | 8 | 24/24 | 0.12 / 2.06 | 57.1 | 0 | 1.08 (2.12) | 2.8 |
| Ziel: Hand auf Tisch | 21 | 58/63 | 0.15 / 2.55 | 57.1 | 0 | 1.41 (2.52) | 2.8 |
| um die Kante (oben <-> unten) | 12 | 36/36 | 0.55 / 2.28 | 56.6 | 0 | 3.01 (3.56) | 6.2 |
| Start: Hand auf Tisch | 15 | 42/45 | 0.17 / 2.43 | 39.6 | 0 | 1.08 (2.60) | 2.7 |
| Kiste niedrig | 6 | 18/18 | 0.47 / 2.52 | 35.0 | 0 | 2.71 (3.51) | 7.0 |
| Kiste hoch | 6 | 15/18 | 2.34 / 2.64 | 27.2 | 0 | 5.07 (5.90) | 11.7 |

Die Zeile "Kiste hoch" enthält noch den ungültigen Fall (Start in der Kiste, 0/3); ohne ihn 15/15.

Der Soll-Abstand 5 cm gilt im Kugelmodell; die echte Geometrie hat dann rund 55 bis 60 mm. Unter 50 mm (echt) in der Mitte lagen nur Läufe, in denen der Planer bewusst den Abstand reduziert hat (`*_reduced`, `rrt`): "angedrückt -> Lauf-Pose" (40 mm) und "Lauf-Pose -> neben der Kiste innen" (35 bzw. 27 mm, enge Stelle zwischen Rumpf und Kiste). Das entspricht der Auslegung (min. 15 mm im Kugelmodell).

![Abstand](bilder/abstand_verlauf.png)

Die Kurven zeigen genau das gewünschte Trichter-Verhalten: Abheben bzw. Aufsetzen glatt aus/in den Kontakt, in der Mitte ≥ 5 cm.

### Planungsweg und -zeit

| Ergebnis (reason) | Laeufe | Planzeit Median [s] | max [s] |
|---|---:|---:|---:|
| optimized | 145 | 0.20 | 1.02 |
| direct | 48 | 0.03 | 0.05 |
| rrt_optimized | 39 | 1.95 | 2.64 |
| no_path_found | 11 | 2.35 | 2.57 |
| rrt_optimized_reduced | 5 | 2.36 | 2.63 |
| rrt | 3 | 1.42 | 1.68 |
| optimized_reduced | 1 | 1.15 | 1.15 |

![Planzeit](bilder/planzeit.png)

Auffällig: 12 von 72 Tischfällen gehen über den RRT (1,6 bis 2,6 s), fast alle zwischen Lauf-Pose bzw. "vor der Kante unten" und einer Kontakt-Pose, obwohl die Bahn am Ende ein einfacher Bogen ist; der Optimierer kommt aus der Geraden nicht heraus, weil die Gerade im Gelenkraum durch die Tischkante führt. Kein Fehler, aber hier ließe sich Zeit sparen (z. B. eine zusätzliche Startbahn "erst anheben, dann über die Kante").

### Matrix der Tischszene

![Matrix](bilder/matrix_tisch.png)

### Bahnen um die Kante und um die Kiste

![Bahnen](bilder/bahnen.png)

- **Um die Tischkante:** aus der aufgelegten Hand hebt der Arm ab, fährt vor der Vorderkante (x ≈ 5 cm vor dem Becken) herunter und unter die Kantenhöhe; zurück symmetrisch. Echter Abstand in der Bahnmitte 57 bis 77 mm.
- **Niedrige Kiste:** sauberer Bogen ~29 cm über die Kiste hinweg.
- **Hohe Kiste:** der Arm geht fast senkrecht hoch über die Kiste (TCP 32 cm über Kistenoberkante, Arm über Kopfhöhe), Fahrtdauer 12 bis 16 s. Vorne herum geht nicht, weil die Kiste an der Tischkante beginnt und der Arm zu kurz ist. Funktional korrekt, aber ein Bewegungsbild, das man real ungern sieht; hier wäre eine Höchstgrenze für den Hub oder eine Rückfrage sinnvoll.

![Kiste](bilder/szene_4.png)

### Physik-Nachfahrt (MuJoCo, Sim-Gains)

| Kategorie | Faelle mit Kontakt nur an Start/Ziel | Kontakt in der Mitte | max. Kraft Mitte [N] | max. Kraft am Ziel [N] | max. Folgefehler [rad] | Endfehler max [mrad] |
|---|---:|---:|---:|---:|---:|---:|
| frei / ueber Tisch | 0 | 0 | 0.0 | 0.0 | 0.111 | 1.2 |
| 1 cm ueber Tisch | 8 | 0 | 0.0 | 1.9 | 0.113 | 5.9 |
| Ziel: Hand auf Tisch | 20 | 0 | 0.0 | 4.2 | 0.113 | 44.2 |
| um die Kante (oben <-> unten) | 8 | 0 | 0.0 | 2.6 | 0.067 | 42.0 |
| Start: Hand auf Tisch | 14 | 0 | 0.0 | 1.7 | 0.113 | 5.5 |
| Kiste niedrig | 6 | 0 | 0.0 | 2.6 | 0.127 | 122.8 |
| Kiste hoch | 5 | 0 | 0.0 | 2.6 | 0.187 | 122.4 |

- **In keinem Lauf Kontakt in der Bahnmitte.** Kontakte nur beim Abheben bzw. Aufsetzen an Start/Ziel, Kräfte klein (max. 7,8 N beim Abheben am Start, am Ziel max. 4,2 N).
- Hand "1 cm schwebend": in der Physik berührt der kleine Finger trotzdem die Platte (1 bis 2 N). Grund ist nicht der Planer: die Inspire-Finger der Sim (Positionsregler kp 10, max. 2 N) hängen unter Schwerkraft ~1 cm durch.
- Folgefehler bis 0,11 rad (0,19 rad bei der hohen Kiste) bei dq-Soll 0 und kd 12, Endfehler < 6 mrad, außer:
  - angedrückt (42 mrad): gewollt, die Platte hält die Hand 3 mm über dem Soll.
  - **Ziel "neben der Kiste innen" (122 mrad, Schulter-Roll):** in MuJoCo stößt der Oberarm (`left_shoulder_yaw_link`) an den Rumpf, weil MuJoCo Meshes als konvexe Hülle rechnet und die Hülle des Rumpfs größer ist als der echte Rumpf (MuJoCo -16 mm, coal-Selbstkollision: frei). Kein Planer-Fehler, aber in der **Sim** sind Posen mit eng am Körper geführtem Oberarm nicht exakt erreichbar (Hand ~3 bis 4 cm daneben). Real nicht betroffen.

## Weitere Beobachtungen

- **Reichweite am Tisch ist klein:** mit flacher Hand sind Ablagestellen nur bis ca. 40 cm vor dem Becken (15 cm hinter der Vorderkante) und bis ca. 30 cm seitlich erreichbar. "Unter die Platte greifen" (4 cm Platte, 81 cm Tischhöhe) war mit keiner geprüften Handhaltung kollisionsfrei erreichbar, deshalb wurde "um die Kante" mit einem Ziel *vor* der Kante 10 cm unter der Oberkante geprüft.
- Startet der Arm *in* einem Objekt (ungültiger Fall in der 35-cm-Szene), meldet der Planer erst nach vollem Budget (2,6 s) `no_path_found` statt sofort einen Grund wie `start_in_collision`. Kleinigkeit, aber für die Bedienung wäre die klare Meldung hilfreicher.
- Wiederholbarkeit: Gerade und optimierte Bahnen sind deterministisch (identische Weglänge), nur RRT-Fälle streuen (max. 16 % Weglänge).

## Vorschläge (Reihenfolge nach Nutzen)

1. Befund 2 beheben (Untergrenze nahe beider Enden = min). Klein, im Versuch ohne Nebenwirkung, macht Ablegen/Anheben auf der Platte erst möglich.
2. Befund 1: kurzfristig Ziel-Grenze als Parameter (35 mm), mittelfristig Kugel-Überstand der Hand korrigieren (Planer und Gate), damit "aufgelegt" wirklich aufliegt.
3. Optional: Startbahn "anheben + über die Kante" für Fahrten aus der Lauf-Pose (spart 1 bis 2 s in diesen 12 von 72 Tischfahrten), Hub-Grenze für sehr hohe Hindernisse, früher Abbruch bei Start im Objekt.

Für 1 und 2 schreibe ich gern Tests dazu (Kontakt-Ziel über exakte Distanz, 1-cm-Absenken) und lasse dann die Planer-/Arm-Gruppe der Suite laufen.

## Reproduktion

Skripte in `skripte/` (außerhalb des Repos, ändern keinen Planer-Code):
```
python3 -m venv venv && . venv/bin/activate && pip install pin mujoco matplotlib PyOpenGL==3.1.7
G1_REPO=/pfad/zu/G1 python tisch_studie.py --reps 3 --ziel-toleranz 0.04 --out out_var        # Durchlauf B (~4 min + Posen)
G1_REPO=... python tisch_studie.py --reps 1 --no-physics --only aufgelegt angedrueckt kiste --out out_default   # A
G1_REPO=... python tisch_studie.py --reps 3 --no-physics --ziel-toleranz 0.04 --floor-min --out out_floormin    # C
python auswerten.py out_var && MUJOCO_GL=osmesa python render.py out_var
```
Rohdaten: `daten/*/ergebnisse.json` (alle Läufe, Posen, Parameter), `daten/variante_toleranz40/trajektorien.json.gz` (Bahnen), vollständige Falltabelle unten.

## Anhang: alle Fälle (Durchlauf B)

| Szene | Start -> Ziel | ok | Ergebnis | Planzeit [s] (3 Laeufe) | Dauer [s] | TCP-Weg / Luftlinie [m] | Umweg | Hub [cm] | exakt min Mitte [mm] | exakt min gesamt [mm] (wo) | F Mitte / Ziel [N] |
|---|---|---|---|---|---:|---|---:|---:|---:|---|---|
| tisch | lauf -> sicher | 3/3 | direct | 0.03, 0.03, 0.03 | 3.2 | 0.40 / 0.36 | 1.11 | 0 | 58 | 58 (index_2 / platte, bei 59 %) | 0.0 / 0.0 |
| tisch | lauf -> ueber_vorne | 3/3 | optimized | 0.29, 0.29, 0.29 | 6.0 | 0.77 / 0.46 | 1.67 | 0 | 59 | 59 (thumb_4 / platte, bei 37 %) | 0.0 / 0.0 |
| tisch | lauf -> ueber_aussen | 3/3 | optimized | 0.31, 0.30, 0.31 | 5.4 | 0.69 / 0.41 | 1.68 | 0 | 59 | 59 (thumb_4 / platte, bei 40 %) | 0.0 / 0.0 |
| tisch | lauf -> schwebend_1cm | 3/3 | optimized/rrt_optimized | 2.04, 1.02, 2.06 | 7.1 | 0.82 / 0.40 | 2.06 | 7 | 59 | 9 (little_2 / platte, bei 100 %) | 0.0 / 1.1 |
| tisch | lauf -> aufgelegt | 3/3 | optimized/rrt_optimized | 0.82, 1.65, 0.88 | 7.2 | 0.69 / 0.39 | 1.75 | 8 | 57 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.3 |
| tisch | lauf -> aufgelegt_aussen | 3/3 | optimized | 0.56, 0.56, 0.56 | 6.2 | 0.62 / 0.35 | 1.80 | 6 | 61 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.2 |
| tisch | lauf -> angedrueckt | 3/3 | optimized/rrt_optimized | 1.72, 1.90, 1.00 | 7.8 | 0.86 / 0.38 | 2.29 | 10 | 60 | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.5 |
| tisch | lauf -> vor_kante_unten | 3/3 | direct | 0.03, 0.03, 0.04 | 1.3 | 0.15 / 0.15 | 1.02 | 0 | - | 63 (base_link / platte, bei 100 %) | 0.0 / 0.0 |
| tisch | sicher -> lauf | 3/3 | direct | 0.05, 0.05, 0.05 | 3.2 | 0.40 / 0.36 | 1.11 | 0 | 58 | 58 (index_2 / platte, bei 40 %) | 0.0 / 0.0 |
| tisch | sicher -> ueber_vorne | 3/3 | direct | 0.05, 0.04, 0.03 | 2.6 | 0.41 / 0.34 | 1.20 | 0 | 71 | 71 (base_link / platte, bei 54 %) | 0.0 / 0.0 |
| tisch | sicher -> ueber_aussen | 3/3 | optimized | 0.09, 0.09, 0.09 | 2.1 | 0.33 / 0.29 | 1.12 | 0 | 81 | 73 (base_link / platte, bei 66 %) | 0.0 / 0.0 |
| tisch | sicher -> schwebend_1cm | 3/3 | optimized | 0.16, 0.16, 0.16 | 3.9 | 0.42 / 0.39 | 1.07 | 0 | 77 | 9 (little_2 / platte, bei 100 %) | 0.0 / 1.2 |
| tisch | sicher -> aufgelegt | 3/3 | optimized | 0.21, 0.17, 0.18 | 4.3 | 0.42 / 0.39 | 1.07 | 0 | 72 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.5 |
| tisch | sicher -> aufgelegt_aussen | 3/3 | optimized | 0.13, 0.13, 0.12 | 3.1 | 0.34 / 0.32 | 1.06 | 0 | 90 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.2 |
| tisch | sicher -> angedrueckt | 3/3 | optimized | 0.17, 0.17, 0.17 | 4.0 | 0.43 / 0.39 | 1.10 | 0 | 74 | -4 (little_2 / platte, bei 100 %) | 0.0 / 4.2 |
| tisch | sicher -> vor_kante_unten | 3/3 | optimized | 0.15, 0.15, 0.14 | 3.3 | 0.44 / 0.33 | 1.32 | 0 | 64 | 61 (index_2 / platte, bei 39 %) | 0.0 / 0.0 |
| tisch | ueber_vorne -> lauf | 3/3 | optimized | 0.30, 0.30, 0.29 | 6.0 | 0.77 / 0.46 | 1.67 | 0 | 59 | 59 (thumb_4 / platte, bei 62 %) | 0.0 / 0.0 |
| tisch | ueber_vorne -> sicher | 3/3 | direct | 0.03, 0.03, 0.03 | 2.6 | 0.41 / 0.34 | 1.20 | 0 | 71 | 71 (base_link / platte, bei 46 %) | 0.0 / 0.0 |
| tisch | ueber_vorne -> ueber_aussen | 3/3 | direct | 0.02, 0.02, 0.02 | 1.0 | 0.14 / 0.13 | 1.02 | 0 | - | 90 (little_2 / platte, bei 78 %) | 0.0 / 0.0 |
| tisch | ueber_vorne -> schwebend_1cm | 3/3 | direct | 0.03, 0.03, 0.03 | 1.6 | 0.13 / 0.13 | 1.04 | 0 | - | 9 (little_2 / platte, bei 100 %) | 0.0 / 1.6 |
| tisch | ueber_vorne -> aufgelegt | 3/3 | direct | 0.03, 0.03, 0.03 | 1.9 | 0.14 / 0.13 | 1.05 | 0 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.6 |
| tisch | ueber_vorne -> aufgelegt_aussen | 3/3 | direct | 0.04, 0.03, 0.03 | 1.9 | 0.18 / 0.17 | 1.05 | 0 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.3 |
| tisch | ueber_vorne -> angedrueckt | 3/3 | optimized | 0.33, 0.24, 0.24 | 2.1 | 0.18 / 0.17 | 1.08 | 0 | - | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.4 |
| tisch | ueber_vorne -> vor_kante_unten | 3/3 | optimized | 0.24, 0.24, 0.22 | 6.0 | 0.75 / 0.33 | 2.27 | 0 | 59 | 59 (thumb_4 / platte, bei 61 %) | 0.0 / 0.0 |
| tisch | ueber_aussen -> lauf | 3/3 | optimized | 0.29, 0.28, 0.29 | 5.4 | 0.69 / 0.41 | 1.68 | 0 | 59 | 59 (thumb_4 / platte, bei 60 %) | 0.0 / 0.0 |
| tisch | ueber_aussen -> sicher | 3/3 | optimized | 0.09, 0.09, 0.09 | 2.1 | 0.33 / 0.29 | 1.12 | 0 | 82 | 73 (base_link / platte, bei 34 %) | 0.0 / 0.0 |
| tisch | ueber_aussen -> ueber_vorne | 3/3 | direct | 0.02, 0.02, 0.02 | 1.0 | 0.14 / 0.13 | 1.02 | 0 | - | 90 (little_2 / platte, bei 24 %) | 0.0 / 0.0 |
| tisch | ueber_aussen -> schwebend_1cm | 3/3 | optimized | 0.07, 0.08, 0.09 | 1.7 | 0.19 / 0.17 | 1.08 | 0 | - | 9 (little_2 / platte, bei 100 %) | 0.0 / 1.9 |
| tisch | ueber_aussen -> aufgelegt | 3/3 | optimized | 0.07, 0.07, 0.06 | 1.9 | 0.19 / 0.18 | 1.07 | 0 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.5 |
| tisch | ueber_aussen -> aufgelegt_aussen | 3/3 | direct | 0.02, 0.02, 0.02 | 1.4 | 0.10 / 0.09 | 1.02 | 0 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.3 |
| tisch | ueber_aussen -> angedrueckt | 3/3 | optimized | 0.10, 0.10, 0.09 | 2.3 | 0.25 / 0.24 | 1.06 | 0 | - | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.6 |
| tisch | ueber_aussen -> vor_kante_unten | 3/3 | optimized | 0.35, 0.34, 0.44 | 5.6 | 0.71 / 0.28 | 2.49 | 0 | 60 | 60 (little_2 / platte, bei 36 %) | 0.0 / 0.0 |
| tisch | schwebend_1cm -> lauf | 3/3 | optimized/rrt_optimized | 1.88, 0.55, 1.73 | 7.2 | 0.84 / 0.40 | 2.12 | 7 | 57 | 9 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | schwebend_1cm -> sicher | 3/3 | optimized | 0.20, 0.18, 0.18 | 3.9 | 0.42 / 0.39 | 1.07 | 0 | 75 | 9 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | schwebend_1cm -> ueber_vorne | 3/3 | direct | 0.03, 0.03, 0.03 | 1.6 | 0.13 / 0.13 | 1.04 | 0 | - | 9 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | schwebend_1cm -> ueber_aussen | 3/3 | optimized | 0.07, 0.07, 0.07 | 1.7 | 0.19 / 0.17 | 1.08 | 0 | - | 9 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | schwebend_1cm -> aufgelegt | 0/3 | no_path_found | 2.34, 2.35, 2.19 | | | | | | | |
| tisch | schwebend_1cm -> aufgelegt_aussen | 3/3 | optimized | 0.06, 0.06, 0.06 | 2.6 | 0.21 / 0.13 | 1.56 | 6 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.2 |
| tisch | schwebend_1cm -> angedrueckt | 3/3 | optimized/optimized_reduced | 1.15, 0.46, 0.45 | 2.8 | 0.23 / 0.09 | 2.52 | 9 | - | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.2 |
| tisch | schwebend_1cm -> vor_kante_unten | 3/3 | optimized | 0.41, 0.41, 0.52 | 6.4 | 0.76 / 0.25 | 2.99 | 9 | 77 | 9 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt -> lauf | 3/3 | optimized | 0.83, 0.76, 0.79 | 7.3 | 0.68 / 0.39 | 1.74 | 7 | 55 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt -> sicher | 3/3 | optimized | 0.17, 0.23, 0.22 | 4.3 | 0.42 / 0.39 | 1.07 | 0 | 74 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt -> ueber_vorne | 3/3 | direct | 0.04, 0.03, 0.03 | 1.9 | 0.14 / 0.13 | 1.05 | 0 | - | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt -> ueber_aussen | 3/3 | optimized | 0.08, 0.09, 0.07 | 1.9 | 0.19 / 0.18 | 1.07 | 0 | - | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt -> schwebend_1cm | 0/3 | no_path_found | 2.05, 2.04, 2.19 | | | | | | | |
| tisch | aufgelegt -> aufgelegt_aussen | 3/3 | optimized | 0.07, 0.07, 0.06 | 2.8 | 0.21 / 0.13 | 1.57 | 7 | - | -1 (little_2 / platte, bei 0 %) | 0.0 / 2.3 |
| tisch | aufgelegt -> angedrueckt | 2/3 | no_path_found/rrt/rrt_optimized | 1.25, 0.71, 2.55 | 2.6 | 0.18 / 0.09 | 2.00 | 6 | - | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.2 |
| tisch | aufgelegt -> vor_kante_unten | 3/3 | rrt_optimized | 1.65, 1.39, 2.28 | 7.4 | 0.85 / 0.25 | 3.42 | 9 | 57 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt_aussen -> lauf | 3/3 | rrt_optimized | 1.77, 1.44, 1.59 | 6.4 | 0.71 / 0.35 | 2.07 | 8 | 59 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt_aussen -> sicher | 3/3 | optimized | 0.17, 0.17, 0.13 | 3.1 | 0.34 / 0.32 | 1.06 | 0 | 90 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt_aussen -> ueber_vorne | 3/3 | direct | 0.03, 0.03, 0.04 | 1.9 | 0.18 / 0.17 | 1.05 | 0 | - | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt_aussen -> ueber_aussen | 3/3 | direct | 0.02, 0.02, 0.02 | 1.4 | 0.10 / 0.09 | 1.02 | 0 | - | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | aufgelegt_aussen -> schwebend_1cm | 3/3 | optimized | 0.06, 0.06, 0.06 | 2.6 | 0.21 / 0.13 | 1.56 | 6 | - | -1 (little_2 / platte, bei 0 %) | 0.0 / 1.4 |
| tisch | aufgelegt_aussen -> aufgelegt | 3/3 | optimized | 0.05, 0.05, 0.06 | 2.8 | 0.21 / 0.13 | 1.57 | 7 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.7 |
| tisch | aufgelegt_aussen -> angedrueckt | 3/3 | optimized | 0.17, 0.15, 0.14 | 3.3 | 0.28 / 0.20 | 1.41 | 8 | - | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.3 |
| tisch | aufgelegt_aussen -> vor_kante_unten | 3/3 | optimized | 0.86, 0.81, 0.80 | 5.2 | 0.62 / 0.21 | 3.03 | 9 | 63 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | angedrueckt -> lauf | 3/3 | rrt_optimized/rrt_optimized_reduced | 2.43, 2.30, 1.78 | 7.8 | 0.72 / 0.38 | 1.90 | 6 | 40 | -4 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | angedrueckt -> sicher | 3/3 | optimized | 0.17, 0.21, 0.17 | 4.0 | 0.43 / 0.39 | 1.10 | 0 | 74 | -4 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | angedrueckt -> ueber_vorne | 3/3 | optimized | 0.20, 0.18, 0.27 | 2.1 | 0.18 / 0.17 | 1.08 | 0 | - | -4 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | angedrueckt -> ueber_aussen | 3/3 | optimized | 0.10, 0.09, 0.09 | 2.3 | 0.25 / 0.24 | 1.06 | 0 | - | -4 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | angedrueckt -> schwebend_1cm | 3/3 | optimized | 0.67, 0.62, 0.60 | 2.8 | 0.24 / 0.09 | 2.60 | 9 | - | -4 (little_2 / platte, bei 0 %) | 0.0 / 1.7 |
| tisch | angedrueckt -> aufgelegt | 2/3 | no_path_found/rrt_optimized | 0.62, 2.54, 0.73 | 2.5 | 0.16 / 0.09 | 1.84 | 6 | - | -4 (little_2 / platte, bei 0 %) | 0.0 / 2.5 |
| tisch | angedrueckt -> aufgelegt_aussen | 3/3 | optimized | 0.10, 0.11, 0.10 | 3.3 | 0.28 / 0.20 | 1.41 | 8 | - | -4 (little_2 / platte, bei 0 %) | 0.0 / 2.2 |
| tisch | angedrueckt -> vor_kante_unten | 3/3 | rrt_optimized/rrt_optimized_reduced | 2.23, 1.66, 2.06 | 7.7 | 0.90 / 0.25 | 3.56 | 11 | 58 | -4 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | vor_kante_unten -> lauf | 3/3 | direct | 0.03, 0.03, 0.03 | 1.3 | 0.15 / 0.15 | 1.02 | 0 | - | 63 (base_link / platte, bei 0 %) | 0.0 / 0.0 |
| tisch | vor_kante_unten -> sicher | 3/3 | optimized | 0.13, 0.13, 0.11 | 3.3 | 0.44 / 0.33 | 1.32 | 0 | 64 | 61 (index_2 / platte, bei 61 %) | 0.0 / 0.0 |
| tisch | vor_kante_unten -> ueber_vorne | 3/3 | optimized | 0.22, 0.23, 0.18 | 6.1 | 0.76 / 0.33 | 2.30 | 0 | 59 | 59 (little_2 / platte, bei 59 %) | 0.0 / 0.0 |
| tisch | vor_kante_unten -> ueber_aussen | 3/3 | optimized | 0.37, 0.32, 0.33 | 5.6 | 0.71 / 0.28 | 2.49 | 0 | 60 | 60 (little_2 / platte, bei 65 %) | 0.0 / 0.0 |
| tisch | vor_kante_unten -> schwebend_1cm | 3/3 | optimized | 0.56, 0.66, 0.40 | 6.4 | 0.76 / 0.25 | 2.99 | 9 | 77 | 9 (little_2 / platte, bei 100 %) | 0.0 / 1.4 |
| tisch | vor_kante_unten -> aufgelegt | 3/3 | rrt_optimized | 1.68, 1.58, 1.70 | 7.6 | 0.88 / 0.25 | 3.56 | 9 | 58 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.6 |
| tisch | vor_kante_unten -> aufgelegt_aussen | 3/3 | optimized | 0.55, 0.54, 0.75 | 5.2 | 0.63 / 0.21 | 3.04 | 9 | 63 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.4 |
| tisch | vor_kante_unten -> angedrueckt | 3/3 | rrt_optimized | 1.99, 2.15, 2.13 | 7.4 | 0.83 / 0.25 | 3.31 | 9 | 59 | -4 (little_2 / platte, bei 100 %) | 0.0 / 1.5 |
| kiste_niedrig | innen -> aussen | 3/3 | optimized | 0.34, 0.33, 0.33 | 7.4 | 0.96 / 0.28 | 3.43 | 37 | 66 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.5 |
| kiste_niedrig | aussen -> innen | 3/3 | optimized | 0.35, 0.39, 0.34 | 7.4 | 0.96 / 0.28 | 3.43 | 37 | 66 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| kiste_niedrig | lauf -> aussen | 3/3 | optimized | 0.69, 0.69, 0.54 | 6.5 | 0.72 / 0.36 | 1.98 | 12 | 72 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.5 |
| kiste_niedrig | lauf -> innen | 3/3 | rrt/rrt_optimized/rrt_optimized_reduced | 1.42, 2.36, 2.52 | 13.2 | 1.49 / 0.42 | 3.51 | 19 | 35 | -1 (little_2 / platte, bei 100 %) | 0.0 / 0.3 |
| kiste_niedrig | aussen -> lauf | 3/3 | optimized | 0.66, 0.70, 0.67 | 6.5 | 0.72 / 0.36 | 1.98 | 12 | 72 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| kiste_niedrig | ueber_vorne -> aussen | 3/3 | optimized | 0.14, 0.14, 0.14 | 2.9 | 0.25 / 0.17 | 1.45 | 2 | - | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.6 |
| kiste_hoch | innen -> aussen | 3/3 | rrt_optimized/rrt_optimized_reduced | 2.53, 2.63, 2.16 | 11.7 | 1.65 / 0.28 | 5.88 | 62 | 69 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.5 |
| kiste_hoch | aussen -> innen | 3/3 | rrt_optimized | 2.49, 2.41, 2.60 | 11.7 | 1.66 / 0.28 | 5.90 | 62 | 69 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| kiste_hoch | lauf -> aussen | 3/3 | rrt_optimized | 1.95, 1.89, 1.91 | 6.6 | 0.73 / 0.36 | 2.02 | 8 | 58 | -1 (little_2 / platte, bei 100 %) | 0.0 / 2.6 |
| kiste_hoch | lauf -> innen | 3/3 | rrt/rrt_optimized/rrt_optimized_reduced | 1.68, 2.64, 2.18 | 16.5 | 2.15 / 0.42 | 5.07 | 59 | 27 | -1 (little_2 / platte, bei 100 %) | 0.0 / 0.3 |
| kiste_hoch | aussen -> lauf | 3/3 | rrt_optimized | 2.28, 2.15, 2.15 | 6.7 | 0.77 / 0.36 | 2.12 | 9 | 57 | -1 (little_2 / platte, bei 0 %) | 0.0 / 0.0 |
| kiste_hoch | ueber_vorne -> aussen | 0/3 | no_path_found | 2.57, 2.54, 2.54 | | | | | | | |

## Nachtrag: nach dem Einbau (PR #62, 2026-11-26)

Gleiche Studie mit dem neuen Planer, 83 Fälle × 3 Läufe mit Physik (Tabellen in `daten/nach_fix/`):

| Punkt | vorher | nachher |
|---|---|---|
| Ziel „Hand liegt auf“ (exakt ≈ −1 mm) | 0/30 (goal_in_collision) | 63/63 Läufe |
| 1 cm absenken / anheben auf dem Tisch | 0/3 | 24/24 |
| Kontakt unterwegs | 0 | 0 |
| Lauf-Pose → Hand auf Tisch außen | RRT, 1,6 s | optimiert, 0,8 s |
| Lauf → in hohe Kiste (Grenzfall Zeitbudget) | 5–6/8 | 5–6/8 (unverändert) |

Die „Kugel“-Spalte in der Kontakt-Tabelle ist unverändert. Abgelehnt wird jetzt erst ab 2 cm **exakter** Eindringtiefe.
Varianten der 30-cm-Startbahn (8 Läufe je Fall) stehen in `daten/nach_fix/startbahn_varianten.log`. Gewählt wurde Variante C: als letzte Startbahn, gleiches Budget.
