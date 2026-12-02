#!/usr/bin/env python3
"""Load optimized deterministic test layouts and validate against the supplied words."""
import hashlib
import json
from generate import normalize
from advent_publish import ROOT, validate, fill_decoys

def refresh_bundle(templates):
    words=json.loads((ROOT/'word_lists.json').read_text(encoding='utf-8'))
    layouts=json.loads((ROOT/'optimized_layouts.json').read_text(encoding='utf-8'))
    if set(words)!=set(templates) or set(layouts)!=set(templates):
        raise ValueError('A feladványazonosítók nem egyeznek.')
    result={}
    for key in sorted(templates):
        old=templates[key]
        layout=layouts[key]
        assert set(layout)=={'rows','cols','board','words','paths'}
        assert layout['words']==[normalize(w) for w in words[key]]
        p={**old,**layout}
        p.pop('id',None)
        p['id']=hashlib.sha256(json.dumps(p,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:20]
        result[key]=p
        print(f'{key}: {p["rows"]} × {p["cols"]}; {len(p["words"])} szó; {p["board"].count("")} kitöltőmező.',flush=True)
    validate(result)
    for p in result.values():
        assert all(fill_decoys(p)['board'])
    return result
