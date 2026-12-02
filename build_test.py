#!/usr/bin/env python3
"""Build a test-only copy of every original game using production code."""
import json
from pathlib import Path
from advent_publish import validate, fill_decoys, require, ROOT
from refresh_puzzles import refresh_bundle

def main():
    data=json.loads((ROOT/"test_puzzles.json").read_text(encoding="utf-8"))
    data=refresh_bundle(data)
    template=(ROOT/"src"/"index.html").read_text(encoding="utf-8")
    require(template.count("/*__PUZZLE__*/")==1 and template.count("</header>")==1)
    dest=ROOT/"dist"
    dest.mkdir(exist_ok=True)
    keys=sorted(data)
    for i,key in enumerate(keys):
        p=fill_decoys(data[key])
        p={**p,"id":"kari-test-"+p["id"]}
        encoded=json.dumps(p,ensure_ascii=False).replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
        prev=f'<a href="{keys[i-1]}.html" aria-label="Előző feladvány">←</a>' if i else '<span aria-hidden="true">←</span>'
        nxt=f'<a href="{keys[i+1]}.html" aria-label="Következő feladvány">→</a>' if i+1<len(keys) else '<span aria-hidden="true">→</span>'
        options="".join(f'<option value="{k}.html"'+(" selected" if k==key else "")+f'>Dec. {int(k)-1}. ({k})</option>' for k in keys)
        nav=f'''<style>
.test-nav{{display:flex;align-items:center;justify-content:center;gap:8px;flex-wrap:wrap;padding:10px 6px;background:#fff0c8;color:#173c2c;font:700 14px system-ui;border-bottom:1px solid #b98636}}
.test-nav a,.test-nav>span{{display:grid;place-items:center;width:42px;height:40px;border-radius:8px;border:1px solid #b98636;text-decoration:none;font-size:26px}}
.test-nav a{{background:#173c2c;color:white}}.test-nav>span{{opacity:.3}}.test-nav select{{font:inherit;color:#173c2c;max-width:145px;padding:8px;border-radius:7px;border:1px solid #b98636;background:#fffaf0}}
</style><nav class="test-nav" aria-label="Tesztfeladványok"><strong>TESZT · {i+1}/{len(keys)}</strong>{prev}<select aria-label="Feladvány választása" onchange="location.href=this.value">{options}</select>{nxt}</nav>'''
        page=template.replace("/*__PUZZLE__*/",encoded).replace("</header>","</header>"+nav)
        (dest/f"{key}.html").write_text(page,encoding="utf-8")
        if i==0:
            (dest/"index.html").write_text(page,encoding="utf-8")
    print(f"{len(keys)} tesztoldal elkészült az eredeti játékforrásból; a forrásazonosítók validálva.")

if __name__=="__main__":
    main()
