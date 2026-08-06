#!/usr/bin/env python3
"""Chinese-aware atom builder for Morris_LT."""
import json, re, argparse
from pathlib import Path

def classify_type(text):
    t = text.lower()
    anti = ["不要","别","避免","错误","陷阱","千万别","切忌","停止","别再","不是因为","误区","病"]
    method = ["如何","步骤","方法","策略","流程","顺序","先","然后","最后","五步","三步","秘诀"]
    case = ["有人","私信","例子","比如","举例","我曾经","当我","经历过","有个"]
    tool = ["工具","app","软件","claude","gpt","gemini","grok","推荐用"]
    if any(w in text for w in anti) and len(text) < 280:
        return "anti-pattern"
    if any(w in text for w in method):
        return "method"
    if any(w in text for w in case):
        return "case"
    if any(w in t for w in tool):
        return "tool"
    if len(text) < 200 and "？" not in text and "?" not in text:
        return "principle"
    return "insight"

def classify_confidence(text, topics):
    if len(text) < 150 and len(topics) <= 2:
        return "high"
    if len(text) < 350 and len(topics) >= 1:
        return "medium"
    return "low"

def extract_knowledge(text):
    cleaned = re.sub(r'https?://\S+', '', text).strip()
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    if len(cleaned) <= 200:
        return cleaned if cleaned else text[:200]
    # prefer first substantial sentence
    parts = re.split(r'[。！？\n]', cleaned)
    cands = [s.strip() for s in parts if len(s.strip()) > 15]
    if cands:
        # pick densest short candidate
        cands.sort(key=lambda s: (abs(len(s)-60), len(s)))
        return cands[0][:200]
    return cleaned[:200]

def classify_topics(text, topic_keywords):
    scores = {}
    for topic, keywords in topic_keywords.items():
        score = sum(1 for kw in keywords if kw.lower() in text.lower())
        if score > 0:
            scores[topic] = score
    if not scores:
        return ["General"]
    return [t for t,_ in sorted(scores.items(), key=lambda x: -x[1])[:3]]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--handle', required=True)
    ap.add_argument('--input', required=True)
    ap.add_argument('--output', required=True)
    ap.add_argument('--topics', required=True)
    ap.add_argument('--topic-skills', default=None)
    args = ap.parse_args()
    handle = args.handle.lstrip('@')
    tweets = json.loads(Path(args.input).read_text())
    topic_keywords = json.loads(Path(args.topics).read_text())
    topic_skills = {}
    if args.topic_skills:
        topic_skills = json.loads(Path(args.topic_skills).read_text())

    atoms = []
    for i, tw in enumerate(tweets, 1):
        text = (tw.get('text') or '').strip()
        if len(text) < 15:
            continue
        topics = classify_topics(text, topic_keywords)
        skills = []
        for t in topics:
            skills.extend(topic_skills.get(t, []))
        skills = list(dict.fromkeys(skills))
        date = (tw.get('time') or '')[:10]
        atom = {
            "id": f"{handle}_{i:04d}",
            "knowledge": extract_knowledge(text),
            "original": text[:500],
            "url": tw.get('url') or f"https://x.com/{handle}/status/{tw.get('id')}",
            "date": date,
            "topics": topics,
            "skills": skills,
            "type": classify_type(text),
            "confidence": classify_confidence(text, topics),
            "likes": tw.get('likes') or 0,
        }
        atoms.append(atom)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open('w') as f:
        for a in atoms:
            f.write(json.dumps(a, ensure_ascii=False) + '\n')

    from collections import Counter
    tc = Counter(t for a in atoms for t in a['topics'])
    ty = Counter(a['type'] for a in atoms)
    conf = Counter(a['confidence'] for a in atoms)
    print(f"atoms={len(atoms)}")
    print("topics:", dict(tc.most_common()))
    print("types:", dict(ty))
    print("confidence:", dict(conf))

if __name__ == '__main__':
    main()
