# morris-lt（定稿 v2 · 人话）

**Repo:** https://github.com/ZIS-SUN/morris-lt-skill

Morris (@Morris_LT) 方法论 skill。  
**主打：说人话、人性、底层原理。** 行情与币文只作心性案例。

## 安装

```text
~/.grok/skills/morris-lt  →  本目录
```

触发：`/morris-lt` · `Morris 会怎么说` · `what would Morris say`

## 语料

| 项 | 数值 |
|---|---|
| 原始抓取 | 1507 |
| 全库原子 | 1391 |
| **人话筛库** | **700** |
| 时间 | 2023-12-31 → 2026-08-06 |

## v2 默认路由（人话优先）

1. 财富顺序（欲望→稀缺→现金流→资产）  
2. 认知模型  
3. 成长 / 注意力  
4. 关系边界  
5. 心定独处  
…  
9. 投资（仅明确交易语境 · 心性入口）

用户说「赚钱」→ **不荐币**，先拆顺序。

## 目录

```text
SKILL.md                 # v2 主 skill
VERSION.md
原子库/atoms.jsonl       # 全库
原子库/atoms_human.jsonl # 人话
references/v2/           # 人话知识包
data/v2_team/            # agent 蒸馏中间产物
```

## 试一句

```text
/morris-lt 我最近总想满仓梭哈证明自己，到底怎么了？
/morris-lt 对人太好总被吃，是不是我太善良？
```


## 开源与安装

```bash
# 克隆后装到用户 skill 目录
git clone https://github.com/ZIS-SUN/morris-lt-skill.git morris-lt
ln -sfn "$(pwd)/morris-lt" ~/.grok/skills/morris-lt
```

或拷贝整个目录到 `~/.grok/skills/morris-lt`。

### 自动使用

- Skill 的 `description` / `when-to-use` 会让 Grok **在相关话题时自动调用**（`disable-model-invocation: false`）。
- 全局规则：`~/.grok/rules/morris-lt-prefer.md`（已写好则所有项目默认偏好本 skill）。
- 手动：`/morris-lt` 或说「Morris 会怎么说」。

### 声明

本 skill 为对公开 X 账号 @Morris_LT 推文的方法论蒸馏与工具化，非官方授权；开源便于自用与二次改进。原作版权归原作者。
