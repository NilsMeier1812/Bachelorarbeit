# Sammelliste Anhang (seit 27.11.2026, Wunsch Nils)

Was aus dem Haupttext in den Anhang wandert. Der Anhang enthält nur relevante Teile der README, keine ganze Anleitung
(Absprache Betreuerin 23.11.). Jedes Kapitel ergänzt nur seinen eigenen Abschnitt, je Punkt: was, Quelle im Repo,
Verweis im Text (Label).

**Seit 08.12.2026:** Verweise nur per `\anh{schluessel}`, im Anhang `\label{anh:schluessel}`, Anmeldung mit
`\baAnhDef` in `ba-makros.tex`. Angemeldet: messreihen, testumgebung, auslegung, armregler, bedienwege (vorhanden),
dokumentation, szenen, startmenue, handprofil, smartphone, controller, planer, betriebsart (geplant).

## Kapitel Umsetzung (chap:umsetzung)

- [ ] Namensvorsätze der Szenenobjekte (grasp_, g1_spawn, station_) und was der Generator daraus macht
      (unitree_mujoco/scene_editor/README.md, build_env_scene.py) – Verweis aus sec:szenen
- [ ] Startmenü: Ablauf Sim/Real, Live-Anzeige, Netzwerk-Assistent (g1pilot README) – Verweis aus sec:bereitstellung
- [ ] Hand-Profil anlegen (Dialog „Neue Hand anlegen“) – Verweis aus sec:hand_profile
- [ ] Smartphone koppeln (Kopplungscode, QR-Code zur Webseite) – Verweis aus sec:smartphone
- [ ] Belegung des Controllers (PS4/Xbox) – Verweis aus sec:controller
- [x] Zeitüberwachung der Bedienwege (bisher Tab. tab:bedienwege_umsetzung), jetzt Kapitel/Anhang_Bedienwege.tex, app:bedienwege (Nils, 01.12., W1) – Verweis aus sec:bedienwege

## Kapitel Evaluation (chap:evaluation, Datei 08_Evaluation.tex)

- [ ] Vollständige Messreihen der Versuche (V4, V5, V7, V8, V9, V11) als Tabellen, im Text nur Mittelwert und Spannweite
      (Daten/kap8/, sobald vorhanden; todo-nils M1/M8) – Verweis aus sec:eval_manipulation (tab:v7) und den übrigen sec:eval_*
- [ ] Planer-Messreihe: Falltabelle aller 83 Fahrten (Erfolg, Planungszeit, Abstand) nach PR #62
      (Daten/kap8/planer/, noch nicht im Repo; todo-nils M11) – Verweis aus sec:eval_manipulation
- [ ] Zuordnung der 60 Betriebsart-Abfragen zu den sieben Gruppen (Datei:Zeile), optional
      (Daten/kap8/v1_betriebsart.py, .csv) – Verweis aus sec:eval_code
- [ ] Schrittfolge der Inbetriebnahme für V9 = Ausschnitt der README-Anleitung (gemeinsam mit Startmenü aus Umsetzung, nicht doppelt)
      – Verweis aus sec:eval_bedienaufwand (heute \ref{anh:dokumentation})
