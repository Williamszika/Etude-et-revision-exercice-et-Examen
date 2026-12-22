#!/usr/bin/env python3
"""Ecrit en une fois les 3 traces obligatoires dans le depot (sans commit).
python3 journal.py <depot> --demande "..." --fait "..." [--fichiers "..."] [--offen "..."] [--deutsch "phrase pour journal/"]"""
import argparse, datetime as dt, pathlib
from zoneinfo import ZoneInfo
p = argparse.ArgumentParser(); p.add_argument('depot')
for k in ('demande', 'fait'): p.add_argument('--' + k, required=True)
for k in ('fichiers', 'offen', 'deutsch'): p.add_argument('--' + k, default='')
a = p.parse_args(); r = pathlib.Path(a.depot); s = r / 'skills/cours-de-pflege'
if not s.is_dir(): raise SystemExit(f'{s} introuvable')
n = dt.datetime.now(ZoneInfo('Europe/Berlin')); d, h, m = n.strftime('%d.%m.%Y'), n.strftime('%H:%M'), n.strftime('%Y-%m')
FR = 'Lundi Mardi Mercredi Jeudi Vendredi Samedi Dimanche'.split(); DE = 'Montag Dienstag Mittwoch Donnerstag Freitag Samstag Sonntag'.split()
def add(f, titel, tag, line):
    t = f.read_text(encoding='utf-8') if f.exists() else titel + '\n'
    L = t.split('\n'); i = next((k for k, x in enumerate(L) if x.startswith('## ') and d in x), None)
    if i is None:
        i = next((k for k, x in enumerate(L) if x.startswith('## ')), len(L)); L[i:i] = [f'## {tag}, {d}', line, '']
    else: L.insert(i + 1, line)
    f.parent.mkdir(parents=True, exist_ok=True); f.write_text('\n'.join(L), encoding='utf-8'); print('+', f)
x = f'- **{h}** — Demande : {a.demande}. Fait : {a.fait}.' + (f' Fichiers : {a.fichiers}.' if a.fichiers else '') + (f' Ouvert : {a.offen}.' if a.offen else '')
add(s / f'journal/{m}.md', f'# Journal — `cours-de-pflege` — {m}\n', FR[n.weekday()], x)
add(r / f'journal/{m}.md', f'# Journal — {m}\n', DE[n.weekday()], f'- **{h}** — {a.deutsch or a.demande + " → " + a.fait}')
f = s / 'HISTORIQUE.md'; c = lambda z: z.replace('|', '/').replace('\n', ' ')
f.write_text(f.read_text(encoding='utf-8').rstrip('\n') + f'\n| {d} | {h} | {c(a.demande)} | {c(a.fait)} | [journal](journal/{m}.md) |\n', encoding='utf-8'); print('+', f)
