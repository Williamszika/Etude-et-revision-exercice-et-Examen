#!/usr/bin/env python3
"""Repetition espacee des questions de Pflege (1-3-7-14-30 jours).
  heute  <json> [n]                                  questions a revoir aujourd'hui (les plus en retard d'abord)
  neu    <json> <thema> <frage> <antwort> <quelle>   ajoute une question (revient demain)
  ok     <json> <id>                                 reponse juste : intervalle suivant
  falsch <json> <id>                                 reponse fausse : revient demain
  stand  <json>                                      bilan par theme
HEUTE=AAAA-MM-JJ dans l'environnement force la date."""
import datetime as dt, json, os, pathlib, sys
from zoneinfo import ZoneInfo
TAGE = [1, 3, 7, 14, 30]
def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd, f, a = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3:]
    now = dt.date.fromisoformat(os.environ['HEUTE']) if os.environ.get('HEUTE') else dt.datetime.now(ZoneInfo('Europe/Berlin')).date()
    db = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {'fragen': []}
    q = db['fragen']; plus = lambda n: (now + dt.timedelta(days=n)).isoformat()
    if cmd == 'heute':
        due = sorted((x for x in q if x['faellig'] <= now.isoformat()), key=lambda x: (x['faellig'], -x['falsch']))
        print(f'{len(due)} faellig')
        for x in due[:int(a[0]) if a else 5]: print(f"[{x['id']}] {x['thema']} | {x['frage']}\n     Antwort: {x['antwort']} ({x['quelle']})")
        return
    if cmd == 'stand':
        for t in sorted({x['thema'] for x in q}):
            z = [x for x in q if x['thema'] == t]
            print(f"{t}: {len(z)} Fragen, {sum(x['stufe'] >= 3 for x in z)} sicher, {sum(x['falsch'] for x in z)}x falsch")
        return
    if cmd == 'neu':
        if len(a) != 4: sys.exit('neu : <thema> <frage> <antwort> <quelle>')
        if any(x['frage'] == a[1] for x in q): print('schon da'); return
        x = dict(id=max([y['id'] for y in q], default=0) + 1, thema=a[0], frage=a[1], antwort=a[2], quelle=a[3], stufe=0, falsch=0, faellig=plus(1)); q.append(x)
    elif cmd in ('ok', 'falsch'):
        x = next((y for y in q if a and str(y['id']) == a[0]), None)
        if not x: sys.exit('id inconnu')
        if cmd == 'ok': x['stufe'] = min(x['stufe'] + 1, len(TAGE) - 1)
        else: x['stufe'] = 0; x['falsch'] += 1
        x['faellig'] = plus(TAGE[x['stufe']])
    else: sys.exit(__doc__)
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text(json.dumps(db, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    print(f"[{x['id']}] naechstes Mal: {x['faellig']}")
main()
