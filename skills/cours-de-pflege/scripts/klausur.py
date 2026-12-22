#!/usr/bin/env python3
"""Klausur d'entrainement.
  start  <uhr.json> <thema> <minuten>   lance le chronometre
  stand  <uhr.json>                     temps restant
  abgabe <uhr.json>                     temps reel utilise
  note   <points> <max>                 note d'entrainement (NRW-Schluessel de klausur-konventionen.md)
  muster <klausuren.json>               points perdus par type de faute (champ "art")"""
import datetime as dt, json, pathlib, sys
from collections import Counter
from zoneinfo import ZoneInfo
ARTEN = {'inhalt', 'operator', 'kette', 'sprache', 'zeit'}
def main():
    a = sys.argv[1:]
    if len(a) < 2: sys.exit(__doc__)
    now = dt.datetime.now(ZoneInfo('Europe/Berlin')); cmd = a[0]
    if cmd == 'note':
        p, m = (float(x.replace(',', '.')) for x in a[1:3])
        if not 0 <= p <= m or m <= 0: sys.exit('points hors limites')
        z = 100 * p / m; n = next((k for k, g in enumerate((90, 75, 60, 50, 35), 1) if z >= g), 6)
        print(f'{p:g}/{m:g} = {z:.1f} % -> Uebungsnote {n} ({"bestanden" if z >= 50 else "nicht bestanden"}, Grenze 50 %)'); return
    f = pathlib.Path(a[1])
    if cmd == 'muster':
        c, n = Counter(), 0; K = json.loads(f.read_text(encoding='utf-8'))['klausuren']
        for k in K:
            for e in k.get('fehler', []): c[e.get('art') if e.get('art') in ARTEN else 'ohne art'] += float(e.get('verloren') or 0); n += 1
        s = sum(c.values()); print(f'{len(K)} Klausur(en), {n} Fehler, {s:g} Punkte verloren' + (' - zu wenig fuer eine Tendenz' if len(K) < 3 else ''))
        for x, v in c.most_common(): print(f'  {x:<9} {v:g} P  {100 * v / s:.0f} %' if s else f'  {x}')
        return
    if cmd == 'start':
        if len(a) != 4 or not a[3].isdigit() or int(a[3]) < 1: sys.exit('start <uhr.json> <thema> <minuten>')
        if f.exists() and 'abgabe' not in json.loads(f.read_text()): sys.exit('Une Klausur est deja en cours : faire abgabe d\'abord')
        e = now + dt.timedelta(minutes=int(a[3])); f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(dict(thema=a[2], minuten=int(a[3]), start=now.isoformat(), ende=e.isoformat()), ensure_ascii=False, indent=1))
        print(f'{a[2]}: Start {now:%H:%M}, Abgabe {e:%H:%M}'); return
    if not f.exists(): sys.exit('aucune Klausur en cours')
    d = json.loads(f.read_text()); g = int((now - dt.datetime.fromisoformat(d['start'])).total_seconds() // 60); r = d['minuten'] - g
    if cmd == 'stand': print(f'{g} Min vorbei, ' + (f'noch {r} Min' if r >= 0 else f'{-r} Min ueber der Zeit'))
    elif cmd == 'abgabe':
        if 'abgabe' in d: sys.exit('deja rendue')
        d.update(abgabe=now.isoformat(), gebraucht=g); f.write_text(json.dumps(d, ensure_ascii=False, indent=1))
        print(f"{d['thema']}: {g} von {d['minuten']} Min" + (f', {-r} Min zu spaet' if r < 0 else ''))
    else: sys.exit(__doc__)
main()
