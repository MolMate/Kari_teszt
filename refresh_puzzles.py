#!/usr/bin/env python3
"""Regenerate all test puzzles from the newly supplied word lists."""
import hashlib
import json
from generate import build
from advent_publish import ROOT, validate, fill_decoys

def refresh_bundle(templates):
    word_lists=json.loads((ROOT/"word_lists.json").read_text(encoding="utf-8"))
    if set(word_lists)!=set(templates):
        raise ValueError("A szólisták és a feladványok azonosítói nem egyeznek.")
    result={}
    for key in sorted(templates):
        old=templates[key]
        config={
            "cim":old["title"],
            "feladvany_azonosito":old["label"],
            "szavak":word_lists[key],
            "megfejtes":old["answer"],
            "nehezseg":"medium",
            "mag":42,
            "ido_mero":old["timer"],
            "gratulacio":old["message"],
        }
        generated=None
        last_error=None
        for seed in range(42, 50):
            config["mag"]=seed
            try:
                generated=build(config)
                if seed!=42:
                    print(f"{key}: a(z) {seed}. maggal sikerült a generálás.",flush=True)
                break
            except ValueError as exc:
                last_error=exc
        if generated is None:
            raise ValueError(f"{key}: nem sikerült érvényes rácsot generálni 8 különböző maggal.") from last_error
        used={i for path in generated["paths"].values() for i in path}
        expected="".join(ch for i,ch in enumerate(generated["board"]) if i not in used)
        if expected!=generated["answerNormalized"]:
            raise ValueError(f"{key}: a generált megfejtés nem egyezik.")
        generated["board"]=[ch if i in used else "" for i,ch in enumerate(generated["board"])]
        body={name:value for name,value in generated.items() if name!="id"}
        generated["id"]=hashlib.sha256(json.dumps(body,ensure_ascii=False,sort_keys=True).encode()).hexdigest()[:20]
        result[key]=generated
        print(f'{key}: {generated["rows"]} × {generated["cols"]}; {len(generated["words"])} szó; leghosszabb szó: {max(map(len,generated["words"]))} betű.',flush=True)
    validate(result)
    for key,puzzle in result.items():
        filled=fill_decoys(puzzle)
        if not all(filled["board"]):
            raise ValueError(f"{key}: maradt üres cella.")
    print("Mind a 22 új szólista érvényes; a megfejtések és a kitöltőbetűk ellenőrizve.",flush=True)
    return result
