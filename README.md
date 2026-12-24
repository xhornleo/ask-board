# Ask Board · 提问画板

把任意候选人简历一键变成 **Apple 无边记 × Apple Pencil 风格** 的交互式单文件 HTML 面试画布。

支持中文、英文、西语三语界面与手写体自适应，零外部运行依赖，双击即可在 Mac、Windows 或 iPad 浏览器离线打开。

---

## 宣传视频

- **1080p 卡点演示视频**：[`assets/promo_ask_board.mp4`](./assets/promo_ask_board.mp4) · 29.3 秒，使用 GoCut 按 128 BPM 节拍剪辑，节奏从容清晰，完整展示全景画布、手绘红圈、1→2→3 追问展开、私密小抄与三语切换。

---

## 核心特性

- **有界无边画布与零误选体验**：点阵画布支持自由拖拽平移、滚轮缩放与 iPad 双指捏合缩放；边界平滑限位不抖动，全页面禁止拖拽误选蓝底文本。
- **双层与分层多点 Apple Pencil 笔迹**：简历白纸上常驻极淡的绿色亮点荧光与红色波浪疑点，点字即可跳到对应问题；切题时清空上一题笔迹、镜头平滑飞向锚点并现画朱红圈线，展开第 2 层追问自动用钴蓝圈线指向新位置、第 3 层用紫色圈线指向第三处位置，单层亦支持同时圈画多个简历点且自动排序防交叉。
- **三段式提问节奏与专业追问漏斗**：内置 **Who/Topgrading 时间线深挖 + 行为漏斗破背稿 + Bar Raiser 红旗信号 + Google 反事实压测** 方法论；严格按 **开场暖场 → 项目经历由远及近、一家聊透 → 个人能力与创新** 推进，一题只问一件事、100% 大白话口语；每层独立配 `i` 私密小抄与可选「打太极补刀」句。
- **零删减还原与作品链接可点**：完整保留多页长简历原文与所有作品集、GitHub、Demo 超链接，支持自动识别外链并在新标签页打开，不触发画布拖拽误选。
- **按面试时长自动配题**：15 到 20 分钟快筛出 4 到 5 组 × 2 层，30 到 40 分钟一面默认出 7 到 8 组 × 3 层，45 到 60 分钟终面出 9 到 11 组 × 3 层。
- **折叠式初筛速判卡**：贴在简历纸正上方，默认仅露结论标签不抢画面，展开可看优缺点、横向对比与过关线。
- **中英西三语原生适配**：按 `meta.lang` 自动切换界面按钮、小抄标签与中英文手写字体，断网时自动降级系统本地手写或楷体。

---

## 页面交互预览

### 1. 全景总览 · 居中白纸简历与左右对称手写便签
![全景总览](https://cdn.jsdelivr.net/gh/xhornleo/ask-board@main/assets/screenshots/01_overview.png)

### 2. 单题聚焦 · Apple Pencil 朱红圈画直击简历锚点
![单题聚焦](https://cdn.jsdelivr.net/gh/xhornleo/ask-board@main/assets/screenshots/02_focus_pencil_circle.png)

### 3. 1→2→3 追问树展开与私密小抄自动避让弹窗
![三层追问树与私密小抄](https://cdn.jsdelivr.net/gh/xhornleo/ask-board@main/assets/screenshots/03_branch_tree_and_info.png)

### 4. 简历顶部折叠速判卡展开
![顶部折叠速判卡](https://cdn.jsdelivr.net/gh/xhornleo/ask-board@main/assets/screenshots/04_verdict_card_expanded.png)

### 5. 原生英文与西语多语种支持
| English · 40 min 完整一面 | Español · 20 min 电话快筛 |
| :---: | :---: |
| ![English Ask Board](https://cdn.jsdelivr.net/gh/xhornleo/ask-board@main/assets/screenshots/05_demo_english_board.png) | ![Spanish Ask Board](https://cdn.jsdelivr.net/gh/xhornleo/ask-board@main/assets/screenshots/06_demo_spanish_board.png) |

---

## 三语脱敏演示样本

仓库自带 3 份完全虚构脱敏的虚拟简历数据与可直接双击打开的 HTML 成品：

| 语言 | 虚构候选人 | 岗位与时长档位 | 数据源文件 | 交互画布 HTML |
| :--- | :--- | :--- | :--- | :--- |
| 中文 | 林致远 | 海外增长与 AI 互动运营 · 40 分钟 8 组 × 3 层 | [`01_lin_zhiyuan_zh.json`](./examples/01_lin_zhiyuan_zh.json) | [`01_lin_zhiyuan_zh.html`](./examples/01_lin_zhiyuan_zh.html) |
| English | Claire Bennett | Senior Global Strategy PM · 40 min 8 × 3 | [`02_claire_bennett_en.json`](./examples/02_claire_bennett_en.json) | [`02_claire_bennett_en.html`](./examples/02_claire_bennett_en.html) |
| Español | Sofía Morales | Product Manager · 20 min Filtro Rápido 5 × 2 | [`03_sofia_morales_es.json`](./examples/03_sofia_morales_es.json) | [`03_sofia_morales_es.html`](./examples/03_sofia_morales_es.html) |

---

## 快速使用

### 方式一：作为 AI Agent Skill 安装

将整个仓库克隆或拷贝到全局技能目录或项目目录：

```bash
# 全局安装，所有项目生效
git clone https://github.com/xhornleo/ask-board.git ~/.gemini/config/skills/ask-board

# 或仅安装在当前工作区
git clone https://github.com/xhornleo/ask-board.git .agents/skills/ask-board
```

安装完成后，直接在对话里发候选人简历图片、PDF 或文本，附上可选的岗位 JD、期望面试时长或你想额外追问的点即可触发：

> 用 ask-board 给这份简历做一张 40 分钟一面画布，重点深挖商业化算账和带队经验。

> Create a 20-minute quick-screen Ask Board in English for this candidate focusing on SQL and cold-start growth.

生成的单文件 HTML 默认保存到 `~/Documents/InterviewBoards/`，按 `日期_姓名_岗位.html` 自动命名。

### 方式二：命令行手动渲染 JSON

脚本仅依赖 Python 3 标准库，无需 `pip install` 任何第三方包：

```bash
python3 scripts/render_board.py \
  --input examples/01_lin_zhiyuan_zh.json \
  --output-dir ~/Documents/InterviewBoards
```

脚本会自动校验 JSON 字段、所有红圈 `anchorId` 以及绿红高亮绑定的题号是否存在，校验通过后打包为独立单文件 HTML。

---

## 面试时长与配题规则

| 面试时长 | 适用场景 | 推荐题量 | 追问层数 |
| :--- | :--- | :--- | :--- |
| 15 到 20 分钟 | 电话快筛 | 4 到 5 组主问，共 8 到 10 问 | 2 层 |
| 30 到 40 分钟，默认 | 常规一面深聊 | 7 到 8 组主问，共 21 到 24 问 | 3 层 |
| 45 到 60 分钟 | 二面与终面拷打 | 9 到 11 组主问，共 27 到 33 问 | 3 层 |

---

## 现场快捷键

| 按键或手势 | 动作 |
| :--- | :--- |
| `→` / `空格` | 切到下一题，自动清空上一题红圈并飞向下一锚点 |
| `←` | 返回上一题 |
| `1` / `2` / `3` | 切换当前题追问展开层级，按 1 收回至主问 |
| `I` | 打开或关闭当前最高展开层的私密小抄弹窗 |
| `O` / 双击空白画布 | 一键切换全景总览与单题聚焦 |
| `Esc` | 关闭小抄弹窗 |
| 拖拽 / 滚轮 / 双指捏合 | 在限定边界内自由平移或缩放画布 |

---

## 仓库目录结构

```text
ask-board/
├── README.md                    # 项目说明、交互预览与使用文档
├── SKILL.md                     # Agent 技能执行流程与配题规则
├── references/
│   ├── schema.md                # JSON 结构与内联标记规范
│   └── questioning_playbook.md  # 时间线深挖、漏斗破背稿与口语化追问手册
├── resources/
│   └── template.html            # Apple 无边记风单文件交互引擎
├── scripts/
│   └── render_board.py          # 零依赖 Python 校验与渲染脚本
├── examples/                    # 中英西三语脱敏虚拟简历与 HTML 成品
└── assets/
    ├── screenshots/             # 6 张 16:9 交互状态高清截图
    └── promo_ask_board.mp4      # GoCut 1080p 卡点宣传视频
```
