#!/usr/bin/env python3
"""Generate four mobile-friendly grids; keep all other puzzles unchanged."""
import hashlib
import json
import random
from pathlib import Path
from generate import candidates, unique_occurrences, DIRS
from advent_publish import validate, fill_decoys

TARGETS = {"06":(7,8), "07":(7,8), "09":(7,8), "16":(8,8)}

def compact(p, key, rows, cols):
    words = [("FENYŐÁG" if key=="16" and w=="KARÁCSONYFATALP" else w) for w in p["words"]]
    answer=p["answerNormalized"]
    rng=random.Random("compact-mobile-2026:"+key)
    n=rows*cols
    opts={w:list(candidates(w,rows,cols,DIRS["medium"])) for w in words}
    if not all(opts.values()):
        raise ValueError(f"{key}: a célrács túl kicsi")
    for attempt in range(3000):
        board=[""]*n
        paths={}
        directions=set()
        ordered=sorted(words,key=lambda w:-len(w)+rng.random()*2)
        for w in ordered:
            choices=[]
            for q in opts[w]:
                if any(board[i] and board[i]!=ch for i,ch in zip(q,w)):
                    continue
                new=sum(not board[i] for i in q)
                if sum(bool(c) for c in board)+new > n-len(answer):
                    continue
                y,x=divmod(q[0],cols); yy,xx=divmod(q[1],cols)
                direction=(yy-y,xx-x)
                group="h" if direction[0]==0 else "v" if direction[1]==0 else "d"
                # Prefer several directions and avoid excessive overlap.
                score=rng.random()*4+new*.55+(2 if group not in directions else 0)
                choices.append((score,q,group))
            if not choices: break
            _,q,group=max(choices,key=lambda item:item[0])
            paths[w]=list(q)
            directions.add(group)
            for i,ch in zip(q,w):board[i]=ch
        else:
            if directions!={"h","v","d"}:continue
            vacant=[i for i,ch in enumerate(board) if not ch]
            if len(vacant)<len(answer):continue
            for i,ch in zip(sorted(rng.sample(vacant,len(answer))),answer):
                board[i]=ch
            if not unique_occurrences(board,words,{w:tuple(q) for w,q in paths.items()},rows,cols):
                continue
            new={**p,"board":board,"words":words,"paths":paths,"rows":rows,"cols":cols}
            new.pop("id",None)
            new["id"]=hashlib.sha256(json.dumps(new,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:20]
            try:
                fill_decoys(new)
            except ValueError:
                continue
            return new
    raise ValueError(f"{key}: nem sikerült a kompakt rács generálása")

def compact_bundle(data):
    validate(data)
    result={**data}
    for key,(rows,cols) in TARGETS.items():
        result[key]=compact(data[key],key,rows,cols)
        print(f"Kompakt rács: {key}: {data[key]['rows']} x {data[key]['cols']} -> {rows} x {cols}; {result[key]['board'].count('')} kitöltőmező",flush=True)
    validate(result)
    for key,p in result.items():
        full=fill_decoys(p)
        assert all(full["board"])
        assert p["answer"]==data[key]["answer"]
        if key not in TARGETS: assert p==data[key]
        elif key=="16": assert p["words"]==[("FENYŐÁG" if w=="KARÁCSONYFATALP" else w) for w in data[key]["words"]]
        else: assert p["words"]==data[key]["words"]
    return result

if __name__=="__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",required=True,type=Path)
    args=parser.parse_args()
    data=json.loads(Path("test_puzzles.json").read_text(encoding="utf-8"))
    args.out.write_text(json.dumps(compact_bundle(data),ensure_ascii=False),encoding="utf-8")
