# q-docs — 马良智能拆录标注知识库

本仓库整理 **马良平台「智能拆录任务」** 的标注规则、培训素材与 Cursor Agent 实操能力，供标注员查阅规则、用 AI 辅助做题，以及维护者迭代文档与 Skill。

---

## 你能用它做什么

| 场景 | 怎么做 |
|------|--------|
| 学习标注规则、查题型/回填/封闭性 | 阅读 `docs/` 下的规则文档 |
| 不确定该挂起还是怎么拉框 | 先看 [问题路由](docs/router.md) |
| 在 Cursor 里让 AI 帮你在马良系统里做题 | 打开马良任务页 + 对 Agent 说「帮我完成这一包标注任务」 |
| 规则有更新、要改 Skill 或文档 | 使用 OpenSpec 工作流（见下文） |

---

## 快速开始

### 1. 人工标注员（只查规则）

1. 从 **[规则总索引](docs/index.md)** 或 **[问题路由](docs/router.md)** 进入。
2. 按三步流程熟悉界面：
   - **① 拆分题块** — 核对题框、答案关联、父子/跨栏/跨页
   - **② 单题标注** — 虚线类型、章节、题型、回填答案、封闭性
   - **③ 提交任务** — 两步都确认后再提交
3. 细节以飞书活文档为准（本地 `docs/` 为快照）：
   - [主规则文档](https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc)
   - [实操常见问题（优先查）](https://scnodailziot.feishu.cn/wiki/BfsSwGFO0itOuOkNinJcXd4WnJb)

### 2. Cursor 用户（AI 辅助实操）

**前置条件**

- 安装 [Cursor](https://cursor.com)，用本仓库作为工作区打开。
- 在 **Cursor 内置浏览器** 中登录马良/题拍拍账号（与系统浏览器登录态不共享）。
- 打开任务生产页，例如：`…/tpp-maliang-public-web/index.html#/task/jfe-mark-task`，或从任务大厅领取「智能拆录任务」。

**让 Agent 开始做题**

在 Cursor Chat 中直接说，例如：

- 「帮我完成这一包标注任务」
- 「按培训流程做马良智能拆录」
- 「拆分题块确认一下当前页」

Agent 会自动加载项目 Skill `maliang-annotation-practice`，按三步流程在浏览器中操作，并在需要时查阅 `docs/malian-annotation-rules/`。

**你需要亲自确认的操作**

Agent **不会擅自** 点击以下按钮，会停下来等你明确说「可以提交」「继续」等：

- 提交任务
- 挂起
- 清空

规则说不清、本地文档和飞书都查不到时，Agent 也会暂停并请你决策。

### 3. 维护者（改文档 / Skill）

本仓库使用 [OpenSpec](https://github.com/Fission-AI/OpenSpec) 管理变更。常用 Cursor 命令（`.cursor/commands/`）：

| 命令 | 作用 |
|------|------|
| `/opsx-explore` | 探索问题、澄清需求 |
| `/opsx-propose` | 一次性生成 proposal / design / specs / tasks |
| `/opsx-apply` | 按 tasks 实施变更 |
| `/opsx-archive` | 归档已完成的 change |

规范与 Skill 的当前真相来源：`openspec/specs/maliang-annotation-practice/spec.md`。

---

## 仓库结构

```
q-docs/
├── README.md                          # 本文件
├── docs/
│   ├── index.md                       # 规则总索引、题型速查
│   ├── router.md                      # 问题路由（推荐新手第二站）
│   └── malian-annotation-rules/       # 规则正文（本地快照）
│       ├── 01-operations.md           # 操作流程、挂起、快捷键
│       ├── 02-frame-rules.md          # 题框、回填、例题、虚线类型
│       ├── 03-question-types-*.md     # 数学 / 语文 / 英语 / 理综文综
│       └── 04-answer-closure.md       # 封闭性
├── .cursor/
│   ├── skills/
│   │   ├── maliang-annotation-practice/   # 马良浏览器实操 Skill
│   │   └── openspec-*/                      # OpenSpec 相关 Skill
│   └── commands/                            # /opsx-* 快捷命令
├── openspec/
│   ├── specs/                             # 已归档的规格说明
│   └── changes/                             # 进行中 / 已归档的变更
├── assets/                                # 规则原文与图片（软链至附件目录）
├── resource_video/                        # 培训视频及 Whisper 转写结果
└── raw_resource/                          # 原始飞书链接等
```

---

## 标注三步流程（摘要）

一包任务通常为 **10 页**，每页题框都确认并保存后，「下一步」才会可用。

### ① 拆分题块

- 用 **Tab** 从上到下、从左到右过每个题框。
- 检查：框是否框全题干、漏框补 **题框(T)**、答案用 **答案(A)** 关联、父子用 **子题(S)** + **父子关联(F)**。
- 本页 OK → **保存** → **下一页**；10 页完成后点 **下一步**。

### ② 单题标注

- **置灰**题：题库已有，点一下确认后跳过。
- **橘色**题：相似题，可按正常题修改。
- 每题必填：虚线类型、章节、**题型**、回填区域与答案、封闭性（如适用）。
- 标题类横幅选虚线类型 **「标题」**，并选对应 **题型**（如填空、简答等）；不能只做虚线类型不选题型。

### ③ 提交任务

两步都完成后，人工确认再点「提交任务」。

常用快捷键（以界面按钮括号为准）：`T` 题框、`A` 答案、`S` 子题、`R` 回填、`D` 删题框、`Shift` 多选/连线。

更完整的清单见 Skill：`.cursor/skills/maliang-annotation-practice/SKILL.md`。

---

## 查规则怎么查

**推荐顺序**

1. [docs/router.md](docs/router.md) — 按「挂起 / 题型 / 回填 / 封闭性」分流  
2. [docs/index.md](docs/index.md) — 章节目录与关键词定位  
3. 飞书 [实操常见问题](https://scnodailziot.feishu.cn/wiki/BfsSwGFO0itOuOkNinJcXd4WnJb) — 实时更新，疑难优先  
4. 飞书 [主规则文档](https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc)  
5. 本地 `docs/malian-annotation-rules/` — 离线快照

向 Cursor Agent 提问时，带上入口词更快命中规则，例如：

- `封闭属性：这道组词题选什么？`
- `回填：连线题无答案怎么做？`
- `题型：阅读理解大框和小题怎么选？`

---

## 培训视频

`resource_video/` 下有培训相关视频；`resource_video/_frames/` 含 Whisper 转写文本（如 `audio.txt`、`audio.srt`）。

Skill 中的实操顺序与疑难表：`.cursor/skills/maliang-annotation-practice/reference-workflow.md`。

飞书原文档内部分大视频未下载，需在线观看，见 [docs/malian-annotation-rules/README.md](docs/malian-annotation-rules/README.md)。

---

## 环境与依赖

- **仅查文档**：无需安装，Markdown 阅读器或 Cursor 即可。
- **视频转写（可选）**：仓库含 `.venv`，曾用于 Whisper；一般标注员不需要自行跑转写。
- **图片资源**：`docs/malian-annotation-rules/assets/` 软链至外部 `assets/图片和附件/`；若图片打不开，请确认附件目录已就位。

---

## 常见问题

**Q：AI 说保存失败，提示「没有选择题目类型」？**  
每道题在「题目详情」里必须勾选题型（选择、填空、标题等）。标题横幅除虚线类型选「标题」外，往往还需按内容选题型；知识讲解类小节标题可能仍要选合适题型或按培训/飞书疑难说明处理。

**Q：AI 能直接帮我提交吗？**  
不会。提交、挂起、清空必须由你在 Chat 里明确确认后才会执行。

**Q：本地规则和飞书不一致怎么办？**  
以飞书为准，尤其是「实操常见问题」wiki。可向维护者提 OpenSpec 变更同步本地快照。

**Q：登录马良后 Agent 仍跳到登录页？**  
在 **Cursor 内置浏览器** 里登录，不要用「已在外部浏览器登录」代替。

---

## 相关链接

| 资源 | 链接 |
|------|------|
| 主规则文档（飞书） | https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc |
| 实操常见问题（飞书） | https://scnodailziot.feishu.cn/wiki/BfsSwGFO0itOuOkNinJcXd4WnJb |
| 本地规则目录说明 | [docs/malian-annotation-rules/README.md](docs/malian-annotation-rules/README.md) |

---

## 贡献与变更

- 文档与 Skill 的变更请走 OpenSpec：`openspec/changes/`。
- 已发布规格：`openspec/specs/maliang-annotation-practice/spec.md`。

如有规则更新，优先更新飞书源文档，再同步本仓库本地快照与 Skill 引用。
