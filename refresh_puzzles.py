#!/usr/bin/env python3
"""Regenerate compact test puzzles without changing the supplied word lists."""
import hashlib
import json
import random
from generate import normalize, candidates, unique_occurrences, DIRS
from advent_publish import ROOT, validate, fill_decoys


def compact(old, words, key):
    words=[normalize(w) for w in words]
    answer=old['answerNormalized']
    total=sum(map(len,words))+len(answer)
    longest=max(map(len,words))
    # Compact, near-square boards, allowing a few overlaps or decoy cells.
    dims=[(r,c) for r in range(5,11) for c in range(r,11)
          if c>=longest and r*c>=total-4]
    dims.sort(key=lambda d: (abs(d[0]-d[1])*3+abs(d[0]*d[1]-total),d[0]*d[1]))
    rng=random.Random('compact-words-2026:'+key)
    for rows,cols in dims:
        n=rows*cols
        opts={w:list(candidates(w,rows,cols,DIRS['medium'])) for w in words}
        for attempt in range(400):
            board=['']*n
            paths={}
            directions=set()
            for w in sorted(words,key=lambda w:-len(w)+rng.random()*2):
                choices=[]
                occupied=sum(bool(c) for c in board)
                for q in opts[w]:
                    if any(board[i] and board[i]!=ch for i,ch in zip(q,w)):
                        continue
                    new=sum(not board[i] for i in q)
                    if occupied+new>n-len(answer):
                        continue
                    y,x=divmod(q[0],cols); yy,xx=divmod(q[1],cols)
                    group='h' if yy==y else 'v' if xx==x else 'd'
                    score=rng.random()*4+new*.55+(2 if group not in directions else 0)
                    choices.append((score,q,group))
                if not choices:
                    break
                _,q,group=max(choices,key=lambda item:item[0])
                paths[w]=list(q)
                directions.add(group)
                for i,ch in zip(q,w):
                    board[i]=ch
            else:
                if directions!={'h','v','d'}:
                    continue
                vacant=[i for i,ch in enumerate(board) if not ch]
                if len(vacant)<len(answer):
                    continue
                for i,ch in zip(sorted(rng.sample(vacant,len(answer))),answer):
                    board[i]=ch
                if not unique_occurrences(board,words,{w:tuple(q) for w,q in paths.items()},rows,cols):
                    continue
                p={**old,'board':board,'words':words,'paths':paths,'rows':rows,'cols':cols}
                p.pop('id',None)
                p['id']=hashlib.sha256(json.dumps(p,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:20]
                try:
                    fill_decoys(p)
                except ValueError:
                    continue
                return p
    raise ValueError(f'{key}: nem sikerült érvényes kompakt rácsot generálni.')


def refresh_bundle(templates):
    word_lists=json.loads((ROOT/'word_lists.json').read_text(encoding='utf-8'))
    if set(word_lists)!=set(templates):
        raise ValueError('A szólisták és a feladványok azonosítói nem egyeznek.')
    result={}
    for key in sorted(templates):
        p=compact(templates[key],word_lists[key],key)
        assert p['words']==[normalize(w) for w in word_lists[key]]
        assert all(p[k]==templates[key][k] for k in ('answer','answerNormalized','label','title','message','timer'))
        result[key]=p
        print(f'{key}: {p["rows"]} × {p["cols"]}; {len(p["words"])} szó; {p["board"].count("")} kitöltőmező.',flush=True)
    validate(result)
    for p in result.values():
        assert all(fill_decoys(p)['board'])
    return result
