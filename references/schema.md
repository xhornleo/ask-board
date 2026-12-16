# Ask Board JSON Schema & Authoring Rules

The renderer script (`scripts/render_board.py`) accepts a single UTF-8 JSON file matching the fictionalized schema example below.

## Top-Level Structure

```json
{
  "meta": {
    "lang": "zh",
    "candidateName": "林致远",
    "role": "高级增长产品经理",
    "interviewDuration": "40 分钟",
    "date": "2026-12-16",
    "boardTitle": "林致远 · 高级增长产品经理 · 面试画布"
  },
  "verdict": {
    "badge": "建议约面",
    "badgeTone": "recommend",
    "headline": "海外小团队买量回本实战突出，运营转产品需重点核实产研统筹深度。",
    "strengths": [
      "在小团队负责全球区 AI 对话产品增长，三个月实现收入覆盖广告投放费",
      "英语流利，具备海外社媒冷启动与多区域付费激励经验"
    ],
    "risks": [
      "独立写产品需求不足半年，未直接带过研发团队",
      "核心项目次留偏低，需核实产品形态与留存归因"
    ],
    "comparison": "对比偏架构型候选人：优势在海外获客网感与落地速度，短板在跨团队研发排期经验。",
    "passRule": "过关：获客回本路径合规可持续，对原生应用留存与混合变现有清晰拆解。",
    "failRule": "Pass：过度依赖短平快流量玩法，对产品架构与长线留存缺乏方法论。"
  },
  "resume": {
    "name": "林致远",
    "subtitle": "海外增长与商业化产品经理",
    "contacts": ["上海", "5 年海外经验", "英语流利", "138-0000-1001", "demo@example.com"],
    "summary": "具备 5 年海外内容与社交产品增长经验，擅长从零验证商业化路径、设计留存机制并推动多区域本地化落地。",
    "sections": [
      {
        "title": "工作经历",
        "entries": [
          {
            "org": "星屿互动科技有限公司",
            "role": "LumiChat 产品与增长负责人",
            "period": "2025.07 – 至今",
            "tags": ["AI 互动应用", "全球市场", "增长与商业化"],
            "bullets": [
              "数据与留存优化：搭建 6 项核心留存看板并复盘首日流失，{{anchor:q1|{{hl:risk:q1|新用户次留由 7.2% 提升至 12.8%}}}}。",
              "商业化实验：通过订阅档位与积分包 A/B 测试，推动项目在{{anchor:q2|{{hl:strength:q2|三个月内实现收入覆盖同期广告投放费用}}}}。"
            ]
          }
        ]
      }
    ]
  },
  "questions": [
    {
      "id": "q1",
      "stage": "摸底核实",
      "minutes": 5,
      "side": "right",
      "anchorId": "q1",
      "anchorLabel": "次留 7.2% → 12.8%",
      "levels": [
        {
          "level": 1,
          "question": "这个产品是独立 App 还是网页端，次留基数怎么偏低？",
          "info": {
            "anchor": "简历显示新用户次留从 7.2% 提升至 12.8%，明显低于常规原生应用基准。",
            "benchmark": "原生娱乐应用常规次留约 28% 至 35%，网页端与商店 App 留存漏斗差异明显。",
            "passCue": "坦诚说明载体形态和流量来源，清楚讲出拉升 5 个百分点的具体产品改动。",
            "warnCue": "回避产品载体与流量质量，把短期落地页转化直接等同于长线留存能力。"
          }
        },
        {
          "level": 2,
          "question": "刚把留存拉起来五个月，怎么考虑现在看新机会？",
          "info": {
            "anchor": "接手当前核心项目时间不长，需核实项目健康度与个人稳定性。",
            "benchmark": "重点区分业务方向调整与个人抗压或协作问题。",
            "passCue": "离职原因透明客观，对下一阶段想深耕的方向有清晰思考。",
            "warnCue": "含糊回避，或把项目问题全部归咎于研发与预算。"
          }
        },
        {
          "level": 3,
          "question": "如果换成独立 App 重做头两天留存，你会先抓哪三件事？",
          "info": {
            "anchor": "检验从网页流量思维切换到原生 App 长期留存的产品能力。",
            "benchmark": "关注首屏破冰、核心体验深度与次日回访触达三个关键环节。",
            "passCue": "能结合具体交互节奏、内容承接与分层召回来拆解，而不只靠发奖励。",
            "warnCue": "思路仍停留在弹窗引导、登录礼包或纯买量换量。"
          }
        }
      ]
    }
  ]
}
```

## Inline Markup Syntax Inside `resume` Strings

You can embed two lightweight markers inside `summary`, `org`, `role`, or `bullets` strings:

1. **Question Anchor** (where the active Apple Pencil crimson stroke wraps):
   - `{{anchor:<anchorId>|exact text}}`
   - Every `question.anchorId` MUST match at least one `{{anchor:<anchorId>|...}}` in `resume`.
2. **Persistent Subtle Highlight** (always faintly visible on the paper; clicking jumps to its linked question):
   - Strength (pale mint highlighter): `{{hl:strength:<questionId>|exact text}}`
   - Risk / probe point (coral-red wavy underline): `{{hl:risk:<questionId>|exact text}}`
   - Every `<questionId>` referenced in `hl` MUST match an existing `question.id`.
3. **Nesting**:
   - Either `{{anchor:q1|{{hl:risk:q1|text}}}}` or `{{hl:risk:q1|{{anchor:q1|text}}}}` is supported.
   - Keep anchored spans concise (4 to 24 characters) so the Apple Pencil crimson circle looks crisp.

## Field Value Conventions

- `verdict.badgeTone`: `"recommend"` (emerald), `"strong"` (blue), `"caution"` (amber), or `"pass"` (rose).
- `question.side`: `"left"` or `"right"`. Balance left and right counts so Overview mode stays symmetrical.
- `question.minutes`: Optional integer suggesting minutes for this topic.
- **Duration scaling**:
  - `15–20 分钟`: 4–5 groups × 2 levels (8–10 questions)
  - `30–40 分钟` (default): 8–9 groups × 3 levels (24–27 questions)
  - `45–60 分钟`: 10–12 groups × 3 levels (30–36 questions)
- `question.levels`: Ordered `[1, 2, 3]` (2 levels for 15–20 min quick screens).
- Spoken questions: 10–22 Chinese characters (or concise spoken English), natural conversational tone, zero leakage of internal strategy or targets.
