#!/usr/bin/env python3
import json, sys
from pathlib import Path

out = Path(sys.argv[1])
inbox = Path(sys.argv[2])
seen = {}
if out.exists():
    for t in json.loads(out.read_text()):
        if t.get('id'):
            seen[str(t['id'])] = t
added = 0
up = 0
if inbox.exists():
    for line in inbox.read_text().splitlines():
        if not line.strip(): continue
        t = json.loads(line)
        tid = str(t.get('id') or '')
        if not tid or not t.get('text'): continue
        old = seen.get(tid)
        if not old:
            seen[tid] = t
            added += 1
        elif len(t['text']) > len(old.get('text') or ''):
            old = dict(old); old['text'] = t['text']
            if t.get('likes'): old['likes'] = t['likes']
            if t.get('time') and not old.get('time'): old['time'] = t['time']
            seen[tid] = old
            up += 1
items = sorted(seen.values(), key=lambda x: x.get('time') or '', reverse=True)
tmp = out.with_suffix('.tmp.json')
tmp.write_text(json.dumps(items, ensure_ascii=False, indent=2))
tmp.replace(out)
print(json.dumps({'total': len(items), 'added': added, 'upgraded': up}, ensure_ascii=False))
