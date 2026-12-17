"""Not-Halt am realen G1 (V5, 07.12.2026): Reaktion des Roboters nach seiner eigenen Uhr.

Nachtrag 17.12.2026 (finaler Check, Punkt 7). Liest die Aufzeichnungen direkt aus v7_gelenkwinkel.zip
(gleicher Ordner) und schreibt v8_roboteruhr.csv. Aufruf: python3 v8_roboteruhr.py

Je Lauf, alle Zeiten in ms ab Eintreffen der Not-Halt-Nachricht (Uhr der Aufzeichnung):
- abbruch_ms: erste Statusmeldung "cancelled" des Armreglers nach dem Not-Halt. Der Armregler sendet sie in
  _on_emergency_stop direkt vor dem kraftlosen Befehl (arm_controller.py:1957-2010@35bc59c). Bei Bedienoberflaeche
  und Smartphone kann sie schon vom vorher gesendeten Abschalten der Arme stammen, aussagekraeftig ist der Controller.
- roboter_ms: Haltemoment bricht ein, nach der Uhr des Roboters (tick_ms der Zustandsmeldungen). Die Roboteruhr
  wird lokal angeglichen: Versatz = kleinster Wert von (Empfangszeit - tick) im Fenster +-1 s um den Not-Halt.
  Kriterium: Summe |tau| von Schulter-Pitch und Ellbogen beider Arme faellt im 15-ms-Fenster unter 50 % des
  Mittels der 150 ms davor.
- umkehr_ms: beide Ellbogen drehen gegen die vorherige Fahrtrichtung (|dq| > 0,1 rad/s), ebenfalls Roboteruhr.
- aufzeichnung_ms: erster Befehl mit kp = 0 an allen Armgelenken in der Aufzeichnung (= Tab. 7.4, t_antrieb_aus_ms).
- versatz_ms: aufzeichnung_ms - roboter_ms.
"""
import csv, gzip, io, os, statistics as st, zipfile

HIER = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(HIER, 'v7_gelenkwinkel.zip')
LAEUFE = [('Controller', r) for r in ('11-28-20', '11-28-40', '11-28-54', '11-31-25', '11-31-41')] + \
         [('Bedienoberfläche', r) for r in ('11-32-01', '11-32-26', '11-32-52', '11-33-12', '11-33-32')] + \
         [('Smartphone', r) for r in ('14-34-10', '14-34-29', '14-34-56')]


def lies(z, name):
    daten = z.read(name)
    if name.endswith('.gz'):
        daten = gzip.decompress(daten)
    zeilen = [l for l in io.StringIO(daten.decode('utf-8')) if not l.startswith('#')]
    r = csv.reader(zeilen)
    kopf = next(r)
    return kopf, list(r)


def auswerten(z, lauf):
    pfad = 'v7_gelenkwinkel/2026-12-07_%s/' % lauf
    h, ist = lies(z, pfad + 'ist.csv.gz')
    _, ev = lies(z, pfad + 'ereignisse.csv')
    tn = [float(t) for t, s, i in ev if s == 'nothalt'][0]
    tc = [float(t) for t, s, i in ev if s == 'status' and '"cancelled"' in i and float(t) >= tn][0]
    hs, so = lies(z, pfad + 'soll.csv')
    kpi = [i for i, c in enumerate(hs) if c.startswith('kp_')]
    tk = [float(x[0]) for x in so if float(x[0]) >= tn and all(float(x[i]) == 0 for i in kpi)][0]
    t = [float(x[0]) for x in ist]
    k = [float(x[1]) / 1000 for x in ist]
    versatz = min(ti - ki for ti, ki in zip(t, k) if tn - 1.0 <= ti <= tn + 1.0)
    kn = tn - versatz
    tau = [h.index(c) for c in ('tau_l_shoulder_pitch', 'tau_l_elbow', 'tau_r_shoulder_pitch', 'tau_r_elbow')]
    dqe = [h.index(c) for c in ('dq_l_elbow', 'dq_r_elbow')]
    ser = {}
    for x, ki in zip(ist, k):
        r = (ki - kn) * 1000
        if -200 <= r <= 400:
            ser[round(r)] = (sum(abs(float(x[i])) for i in tau), [float(x[i]) for i in dqe])
    rs = sorted(ser)
    basis = st.mean(ser[r][0] for r in rs if -150 <= r < 0)
    a = None
    for r in rs:
        if r < 0:
            continue
        w = [ser[q][0] for q in rs if r <= q < r + 15]
        if len(w) >= 5 and st.mean(w) < 0.5 * basis:
            a = r
            break
    sgn = [st.mean(ser[r][1][j] for r in rs if -60 <= r < 0) for j in range(2)]
    b = None
    for r in rs:
        if r < 0:
            continue
        v = ser[r][1]
        if all(v[j] * sgn[j] < 0 and abs(v[j]) > 0.1 for j in range(2)):
            b = r
            break
    return (tc - tn) * 1000, a, b, (tk - tn) * 1000


def kurz(werte):
    return '%.0f (%.0f bis %.0f)' % (st.median(werte), min(werte), max(werte))


def main():
    zeilen = []
    with zipfile.ZipFile(ZIP) as z:
        for ausloeser, lauf in LAEUFE:
            ab, rob, umk, auf = auswerten(z, lauf)
            zeilen.append(dict(ausloeser=ausloeser, lauf='2026-12-07_' + lauf, abbruch_ms=round(ab, 1),
                               roboter_ms=rob, umkehr_ms=umk, aufzeichnung_ms=round(auf, 1),
                               versatz_ms=round(auf - rob, 1)))
    with open(os.path.join(HIER, 'v8_roboteruhr.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(zeilen[0]), delimiter=';')
        w.writeheader()
        w.writerows(zeilen)
    print('%-17s %-28s %-28s %-28s %-28s %s' % ('Ausloeser', 'Abbruch gemeldet', 'Roboter: Moment bricht ein',
                                                 'Ellbogen kehren um', 'kp = 0 in Aufzeichnung', 'Aufzeichnung - Roboter'))
    for gruppe in ('Controller', 'Bedienoberfläche', 'Smartphone', None):
        zz = [z for z in zeilen if gruppe is None or z['ausloeser'] == gruppe]
        print('%-17s %-28s %-28s %-28s %-28s %s' % (gruppe or 'alle', kurz([z['abbruch_ms'] for z in zz]),
              kurz([z['roboter_ms'] for z in zz]), kurz([z['umkehr_ms'] for z in zz]),
              kurz([z['aufzeichnung_ms'] for z in zz]), kurz([z['versatz_ms'] for z in zz])))


if __name__ == '__main__':
    main()
