## Context

仓库已有马良规则文档（`docs/malian-annotation-rules/`）与 OpenSpec 工作流 Skill，但缺少「如何在浏览器里按培训视频的节奏做智能拆录」的 Agent Skill。培训视频《做题流程+讲解+实操.mp4》（约 31 分钟）前半讲解「重点及疑难案例」，后半叠加「以下为老师的实操演示」；配套《实操.mp4》（约 6 分钟）集中展示拆题块操作。用户已能登录马良并打开任务页，需要 Agent 按 Skill 操控页面完成实操。

## Goals / Non-Goals

**Goals:**

- 产出可自动发现的项目 Skill：触发词含「马良」「智能拆录」「拆题」「单题标注」「做题实操」等
- Skill 编码三步工作流、快捷键、每页/每题检查清单、危险操作确认、疑难案例处理入口
- 细则仍指向现有规则文档（渐进披露），避免把 01–04 全文塞进 SKILL.md
- 实现任务清晰，便于 `/opsx:apply` 一次落地

**Non-Goals:**

- 不改造马良 Web 产品或后端
- 不在 Skill 内嵌入完整题型封闭性细则（已有 03/04 章）
- 不要求运行时播放视频；视频只作为编写 Skill 的来源
- 不自动无人值守批量提交任务

## Decisions

### 1. Skill 放在项目 `.cursor/skills/`，不放个人目录

- **选择**：`.cursor/skills/maliang-annotation-practice/`
- **理由**：与本仓库规则文档、视频资源同源，便于团队共享；现有 openspec-* Skill 已采用同一布局
- **备选**：`~/.cursor/skills/` — 跨项目可用，但本任务强依赖本仓库 docs，不如项目级清晰

### 2. SKILL.md 写「流程+检查清单」，细节用 reference + 链到 docs

- **选择**：主文件 < 300 行；`reference-workflow.md`（视频提炼的步骤与疑难）、按需 `Read` `docs/malian-annotation-rules/*.md`
- **理由**：符合 create-skill「渐进披露」；Agent 实操时先读 SKILL，遇题型再读对应章节
- **备选**：单文件塞满规则 — 易超上下文、难维护

### 3. 浏览器交互约定写进 Skill

- **选择**：明确使用 Cursor 浏览器 MCP；登录态不共享时要求用户先登录；操作前 lock、完成后 unlock；挂起/清空/提交须用户确认
- **理由**：实操对话已验证登录隔离与页面结构（题/答双栏、操作区快捷键、三步进度条）

### 4. 快捷键以界面标注 + 规则文档为准

- **选择**：Skill 中固化常用键：`T` 题框、`A` 答案、`S` 子题、`F` 父子、跨栏/跨页（界面 `B`/`P` 等，以当前页按钮文案为准）、`R` 回填（单题标注）、`D`/`X` 删除、`Tab` 切换题框、`Shift` 多选关联
- **理由**：视频与 `01-operations.md` 一致；个别键名以线上按钮括号为准，避免写死过时字母

### 5. 疑难案例做成「决策表」而非逐条抄飞书

- **选择**：在 reference 中收录视频强调的高优先级坑（残题虚线、答案框删不掉、重复数据回第一步、题干顺序、连线题、跨页后半选填题型、置灰跳过、橘色可改等）
- **理由**：完整飞书案例会膨胀；Skill 需要的是触发条件 → 动作

## Risks / Trade-offs

- [界面改版导致快捷键/按钮文案变化] → Skill 写「以页面按钮括号快捷键为准」；遇到不匹配先 snapshot 再操作  
- [误提交/误挂起] → 危险操作 MUST 询问用户；默认只做到可提交状态并汇报  
- [视频字幕 OCR/抽帧遗漏细节] → apply 阶段对照 `01-operations.md` 与抽帧笔记交叉校验；用户可在实操中纠偏后更新 Skill  
- [规则文档与视频口径冲突] → 以规则文档为权威，视频补充「顺序与习惯」；冲突处在 Skill 中标注「以 docs 为准」

## Migration Plan

1. `/opsx:apply` 创建 Skill 目录与文件  
2. 用一次真实任务（已登录马良）走通第一步拆题检查，验证清单可用  
3. 无需回滚数据库；删除 Skill 目录即可回退  

## Open Questions

- Skill 是否默认 `disable-model-invocation: false`（允许按描述自动触发）——建议 **允许自动触发**，因实操场景明确  
- 空 change `maliang-annotation-practice-skill` 是否删除——可在 apply 时清理或 archive，避免混淆
