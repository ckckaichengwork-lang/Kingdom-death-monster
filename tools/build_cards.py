#!/usr/bin/env python3
"""Rebuild cards.json from the fan-made KDM Manager API data.

Usage:
    git clone --depth 1 https://github.com/theLaborInVain/kdm-manager-api /tmp/kdm-manager-api
    python3 tools/build_cards.py /tmp/kdm-manager-api [cards.json]

The KDM Manager code is MIT-licensed. Card names and text belong to Kingdom Death.
Only literal Python dicts in app/assets/** are read (with ast.literal_eval); nothing is executed.
"""
import ast, glob, html, json, os, re, sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/tmp/kdm-manager-api'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(__file__), '..', 'cards.json')
A = os.path.join(SRC, 'app', 'assets')

def groups(pattern):
    """Yield (group_name, key, dict) for every named asset in matching files."""
    for f in sorted(glob.glob(os.path.join(A, pattern))):
        tree = ast.parse(open(f, encoding='utf-8').read())
        for node in tree.body:
            if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
                try:
                    d = ast.literal_eval(node.value)
                except Exception:
                    continue
                for k, v in d.items():
                    if isinstance(v, dict) and v.get('name'):
                        yield node.targets[0].id, k, v

def index(pattern):
    return {k: v for _, k, v in groups(pattern)}

ICON = {('kdm_font', 'a'): '(activation)', ('kdm_font', 'c'): '(movement)', ('kdm_font', 'd'): '(endeavor)',
        ('kdm_font', 'g'): '(endeavor)', ('kdm_font_10', 'b'): 'AI card', ('kdm_font_2', 'b'): 'head', ('kdm_font_2', 'h'): 'affinity'}

def clean(s, joiner='\n'):
    if not s:
        return ''
    if isinstance(s, (list, tuple)):
        s = ' '.join(map(str, s))
    s = re.sub(r'<font class="(kdm_font(?:_10|_2)?)[^"]*">(\w)</font>', lambda m: ICON.get((m.group(1), m.group(2)), ''), str(s))
    s = re.sub(r'<tr[^>]*>', ' · ', s)
    s = re.sub(r'<br\s*/?>', joiner, s)
    s = re.sub(r'<[^>]+>', ' ' if joiner == ' ' else '', s)
    s = html.unescape(s)
    return re.sub(r'[ \t]+', ' ', s).strip() if joiner == '\n' else re.sub(r'\s+', ' ', s).strip()

label = lambda x: (x or 'core').replace('_', ' ').title()
SIDES = ['top', 'right', 'bottom', 'left']

loc = index('locations/*.py')
inn_ix = index('innovations/*.py')
res_ix = index('resources/*.py')
gear_ix = index('gear/*.py')
nm = lambda tbl, h: tbl[h]['name'] if h in tbl else h.replace('_', ' ').title()

# ---- gear ----
gear, seen = [], set()
for grp, k, v in groups('gear/*.py'):
    if v.get('beta') or v['name'].lower() in seen:
        continue
    seen.add(v['name'].lower())
    kw = v.get('keywords', [])
    g = {'n': v['name'], 't': 'weapon' if 'weapon' in kw else 'armor' if 'armor' in kw else 'item',
         'kw': ', '.join(kw), 'x': label(v.get('expansion') or 'core')}
    if 'speed' in v:
        g.update(spd=str(v['speed']), acc=f"{v['accuracy']}+", str=str(v['strength']))
    if 'armor' in v:
        g['arm'] = str(v['armor'])
    locs = []
    if v.get('location'):
        locs = [{'chest': 'body', 'armos': 'arms'}.get(v['location'], v['location'])]
    if v.get('aux_location'):
        locs.append(v['aux_location'])
    if locs:
        g['loc'] = locs
    if v.get('rules'):
        g['rules'] = ', '.join(map(str, v['rules']))
    d = clean(v.get('desc'))
    ab = v.get('affinity_bonus')
    if ab:
        parts = [f"{n} {c}{' (puzzle)' if kind == 'puzzle' else ''}" for kind, cols in ab.get('requires', {}).items() for c, n in cols.items()]
        d = (d + '\n' if d else '') + f"Affinity bonus ({', '.join(parts)}): {clean(ab.get('desc', ''))}"
    if d:
        g['d'] = d
    if v.get('affinities'):
        g['aff'] = [v['affinities'].get(s, '') for s in SIDES]
    # crafting location
    h = v.get('type') or grp
    if h in loc:
        g['at'] = loc[h]['name']
    elif h == 'starting_gear':
        g['at'] = 'Starting gear'
    elif 'rare' in h:
        g['at'] = 'Rare gear'
    # recipes
    rcs = []
    for r in v.get('recipes') or []:
        o = {'loc': [nm(loc, x['handle']) + (f" (level {x['level']})" if x.get('level') else '') if isinstance(x, dict) else nm(loc, x) for x in r.get('locations', [])]}
        rh = r.get('resource_handles')
        if isinstance(rh, dict) and rh:
            o['res'] = {nm(res_ix, hh): n for hh, n in rh.items()}
        rt = r.get('resource_types') or r.get('reqource_types')
        if rt:
            o['ty'] = dict(rt)
        if r.get('innovations'):
            o['inn'] = [nm(inn_ix, x) for x in r['innovations']]
        if r.get('gear_handles'):
            o['gear'] = {nm(gear_ix, hh): n for hh, n in r['gear_handles'].items()}
        extra = ' '.join(str(r[x]) for x in ('prefix_text', 'suffix_text', 'misc', 'undefined_ingredient') if r.get(x))
        if r.get('endeavor_tokens') or r.get('endeavors'):
            extra = (extra + ' Costs endeavors.').strip()
        if r.get('crafting_process'):
            extra = (extra + ' Special crafting process.').strip()
        if extra:
            o['note'] = clean(extra, ' ')
        rcs.append(o)
    if rcs:
        g['rc'] = rcs
    gear.append(g)

# ---- fighting arts, disorders, abilities/impairments ----
fa = [{'n': v['name'], 'd': clean(v.get('desc')), 'k': {'secret_fighting_art': 'secret', 'strain': 'strain'}.get(grp, ''),
       'x': label(v.get('expansion') or 'core')} for grp, k, v in groups('fighting_arts/*.py') if not v.get('beta')]
dis = [{'n': v['name'], 'd': clean(v.get('survivor_effect')), 'x': label(v.get('expansion') or 'core')} for grp, k, v in groups('disorders/*.py')]
ai = [{'n': v['name'], 'd': clean(v.get('desc') or v.get('summary')), 'k': grp.replace('_', ' '), 'x': label(v.get('expansion') or 'core')}
      for grp, k, v in groups('abilities_and_impairments/*.py')]

# ---- innovations (survival limit + survival actions) ----
inn = []
for f in sorted(glob.glob(os.path.join(A, 'innovations', 'definitions.py'))):
    tree = ast.parse(open(f, encoding='utf-8').read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Dict):
            for k, v in ast.literal_eval(node.value).items():
                if not v.get('name'):
                    continue
                d = ' '.join(x for x in [clean(v.get('desc'), ' '), clean(v.get('settlement_buff'), ' '), clean(v.get('survivor_buff'), ' ')] if x)
                e = {'n': v['name'], 'x': (v.get('expansion') or 'core').replace('_', ' ').title()}
                if d: e['d'] = d
                if v.get('survival_limit'): e['sl'] = v['survival_limit']
                if v.get('survival_action'): e['sa'] = v['survival_action'].title()
                inn.append(e)

# ---- resources & locations ----
res = []
for k, v in res_ix.items():
    t = (v.get('type') or '').replace('_resources', '').replace('_', ' ').title() or label(v.get('expansion'))
    e = {'n': v['name'], 'ty': t, 'kw': v.get('keywords', []), 'x': label(v.get('expansion'))}
    d, fl = clean(v.get('desc'), ' '), clean(v.get('flavor_text'), ' ')
    if d and d != fl:
        e['d'] = d[:300]
    res.append(e)
locs = [{'n': v['name'], 'x': label(v.get('expansion'))} for v in loc.values()]

data = {'src': 'KDM Manager API (github.com/theLaborInVain/kdm-manager-api)', 'gear': gear, 'fa': fa, 'dis': dis, 'ai': ai, 'inn': inn, 'res': res, 'loc': locs}
out = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
open(OUT, 'w', encoding='utf-8').write(out)
print(f'wrote {OUT}: {len(gear)} gear, {len(fa)} fighting arts, {len(dis)} disorders, {len(ai)} abilities/impairments, '
      f'{len(inn)} innovations, {len(res)} resources, {len(locs)} locations, {len(out)//1024} KB')
