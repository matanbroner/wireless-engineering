"""Render discrete parameter sweeps from the book's trusted Python examples."""
from decimal import Decimal
from html import escape
from pathlib import Path
import json
import math
import re

REFERENCES = json.loads(Path('references.json').read_text())


def axis(label, config):
    lo, hi, step, default = map(Decimal, config.split())
    assert step > 0 and lo <= default <= hi and (hi-lo) % step == 0, config
    vals = [lo + i*step for i in range(1+int((hi-lo)/step))]
    return dict(label=label, values=[int(v) if v == int(v) else float(v) for v in vals],
                initial=vals.index(default))


def clean(v):
    assert math.isfinite(v)
    return 0 if abs(v) < 1e-11 else float(f'{v:.9g}')


def prepare(raw, chapter):
    """Keep the executable source next to its text. Build only reviewed lessons."""
    labs = {}
    def sweep(match):
        config, code, note = match.groups()
        a, rx, b, ry, result = config.split('|')
        x, y = axis(a, rx), axis(b, ry)
        scope = {}
        program = code.split('\nx, y = ')[0]
        exec(compile(program, f'lessons/{chapter:02}.md', 'exec'), scope)
        measure = scope['measure']
        rows = [[clean(measure(u, v)) for u in x['values']] for v in y['values']]
        ix, iy = x['initial'], y['initial']
        u, v = x['values'][ix], y['values'][iy]
        assert f'x, y = {u}, {v}' in code, (chapter, config, u, v)
        data = dict(x=x, y=y, label=result, rows=rows)
        if chapter == 40 and 'simulate' in scope:
            data['ledger'] = [[scope['simulate'](xx, yy) for xx in x['values']]
                              for yy in y['values']]
        n = len(labs)+1
        serialized = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<',r'\u003c')
        title = escape(result)
        labs[n] = f'''<section class="sweep tabular-nums" aria-label="{title}">
<h3>{title}</h3>
<script type="application/json">{serialized}</script>
<div class="controls"></div><div class="viz-row"></div>
<div aria-live="polite" class="readout"></div>
<svg class="graph" role="img" aria-label="{title}"></svg>
<div class="ledger"></div>
<small>Each dot is a Python result. The selected point updates the code below.</small>
</section>'''
        default = rows[iy][ix]
        return (f'@lab {n}\n\n```python\n{code}```\n\n'
                f'**At reset** — {result} = **{default:.5g}**. {note}')
    raw = re.sub(r'@sweep (.*?)\n\n```python\n(.*?)```\n\n@result ([^\n]+)', sweep, raw, flags=re.S)
    def refs(m):
        return 'Further reading — ' + ' · '.join(
            f'[{REFERENCES[int(n)][0]}]({REFERENCES[int(n)][1]})' for n in m[1].split())
    raw = re.sub(r'^@refs (.*)', refs, raw, flags=re.M)
    assert '@sweep' not in raw and '@result' not in raw
    return raw, labs
