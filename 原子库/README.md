# 原子库（定稿 v1）

## 字段

| Field | 说明 |
|---|---|
| id | `Morris_LT_0001` 递增 |
| knowledge | 蒸馏出的一句知识点 |
| original | 原推文（≤500 字截断存储；抓取时为全文） |
| url | 推文链接 |
| date | YYYY-MM-DD |
| topics | 主题列表 |
| skills | 对应 section slug（morris_lt-*） |
| type | principle / method / case / anti-pattern / insight / tool |
| confidence | high / medium / low |
| likes | 点赞数（辅助排序） |

## 定稿统计

| 项 | 数值 |
|---|---|
| Atoms | **1391** |
| high / medium / low | 990 / 349 / 52 |
| principle | 903 |
| anti-pattern | 185 |
| method | 129 |
| insight | 89 |
| case | 50 |
| tool | 35 |
| Time | 2023-12-31 → 2026-08-06 |

## 主题分布（约）

- 投资交易与市场心性：561  
- 财富顺序与价值创造：429  
- 成长自律与注意力：272  
- 认知升级与世界模型：270  
- 社会文明与制度：177  
- 人性关系与边界：144  
- 自由独立与心定修行：79  
- AI 与工具工作流：76  
- 教育育儿与原生家庭：66  
- General：286（弱匹配，多标签时的兜底）

## 重建命令

```bash
cd "/Users/zishen/Desktop/工作服务/蒸馏/Morris_LT"
python3 scripts/filter_tweets.py \
  --input data/all-original-tweets.json \
  --output data/filtered-tweets.json
python3 scripts/build_atoms_zh.py \
  --handle Morris_LT \
  --input data/filtered-tweets.json \
  --output 原子库/atoms.jsonl \
  --topics data/topics.json \
  --topic-skills data/topic_skills.json
```
