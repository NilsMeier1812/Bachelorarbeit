# Sammelliste Anhang (seit 27.11.2026, Wunsch Nils)

Was aus dem Haupttext in den Anhang wandert. Der Anhang enthält nur relevante Teile der README, keine ganze Anleitung
(Absprache Betreuerin 23.11.). Jedes Kapitel ergänzt nur seinen eigenen Abschnitt, je Punkt: was, Quelle im Repo,
Verweis im Text (Label).

**Seit 08.12.2026:** Verweise nur per `\anh{schluessel}`, im Anhang `\label{anh:schluessel}`, Anmeldung mit
`\baAnhDef` in `ba-makros.tex`.

## Gliederung (Nils, 08.12.2026, Doc https://claude.ai/artifact/6C5v8Gn7ERkZArXumqmEHq)

Reihenfolge nach erstem Verweis im Haupttext. Weiches Maximum 20 Seiten (Stand 08.12.: 18 S.). Code-Bezug BA-Stable 6d519dc.

| Teil | Datei | Schlüssel | Verweis aus |
|---|---|---|---|
| A Auszüge aus der Dokumentation | Kapitel/Anhang_Dokumentation.tex | dokumentation | Konzept (Bedienkonzept, Bedienwege) |
| A.1 Inbetriebnahme | | inbetriebnahme | Evaluation sec:eval_bedienaufwand |
| A.2 Startmenü und Netzwerk-Assistent | | startmenue | Umsetzung sec:bereitstellung |
| A.3 Namensvorsätze der Szenenobjekte | | szenen | Umsetzung sec:szenen |
| A.4 Hand-Profil anlegen | | handprofil | Umsetzung sec:hand_profile |
| A.5 Belegung des Controllers | | controller | Umsetzung sec:controller |
| A.6 Smartphone koppeln | | smartphone | Umsetzung sec:smartphone |
| A.7 Not-Halt und Voll-Notaus bedienen | | nothaltbedienung | Umsetzung sec:bedienoberflaeche |
| A.8 Nachrichtenformat der Arm-API | | armapi | Umsetzung sec:entwickler_api |
| B Auslegungswerte der Umsetzung | Kapitel/Anhang_Umsetzung.tex | auslegung, armregler, bedienwege | Umsetzung |
| C Testumgebung der Versuche | Kapitel/Anhang_Testumgebung.tex (bis 08.12. Anhang_A.tex) | testumgebung | Evaluation sec:testumgebung, sec:eval_echtzeit |
| D Messreihen | Kapitel/Anhang_Messreihen.tex | messreihen, messechtzeit, planer, messnothalt | Evaluation |

- Tabellen in D erzeugt `python3 Daten/kap8/anhang_messreihen.py` aus den Zip-Dateien, Werte nicht von Hand ändern.
- Nicht aufgenommen (Nils F5): Zuordnung der Betriebsart-Abfragen, Sim-Real-Vergleich je Pose (steht schon im Text).
- Controller-Grafik A.5 erledigt (09.12., `Bilder/tikz/controller-belegung.tex`).
- Offen bei Nils: Bildschirmfotos Startmenü und Smartphone-Seite, Angaben in C.
- Neuer Anhang: Schlüssel mit `\baAnhDef` anmelden, hier eintragen, im Text mit `\anh{…}` verweisen.
