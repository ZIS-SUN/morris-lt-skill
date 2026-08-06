#!/usr/bin/env python3
"""Step 2: filter & clean Morris_LT tweets."""
import json, re
from pathlib import Path
import argparse

URL_ONLY = re.compile(r'^\s*https?://\S+\s*$', re.I)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    raw = json.loads(Path(args.input).read_text())
    seen = set()
    out = []
    stats = dict(raw=len(raw), short=0, reply=0, link_only=0, rt=0, dup=0, kept=0)
    for t in raw:
        tid = str(t.get('id') or '')
        text = (t.get('text') or '').strip()
        if not tid or tid in seen:
            stats['dup'] += 1
            continue
        if len(text) < 15:
            stats['short'] += 1
            continue
        if text.startswith('RT @'):
            stats['rt'] += 1
            continue
        if text.startswith('@') or t.get('is_reply'):
            stats['reply'] += 1
            continue
        if URL_ONLY.match(text):
            stats['link_only'] += 1
            continue
        seen.add(tid)
        out.append(t)
        stats['kept'] += 1
    out.sort(key=lambda x: x.get('time') or '', reverse=True)
    Path(args.output).write_text(json.dumps(out, ensure_ascii=False, indent=2))
    print(json.dumps(stats, ensure_ascii=False, indent=2))
    if out:
        print('newest', out[0].get('time'))
        print('oldest', out[-1].get('time'))

if __name__ == '__main__':
    main()
