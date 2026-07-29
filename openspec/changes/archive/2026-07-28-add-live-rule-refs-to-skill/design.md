## Context

`maliang-annotation-practice` Skill 已有本地规则文档索引（`docs/malian-annotation-rules/`），但两个飞书活文档未在 Skill 中出现：
- **规则文档**（主规则）：`https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc`
- **实操常见问题**（实时更新 QA）：`https://scnodailziot.feishu.cn/wiki/BfsSwGFO0itOuOkNinJcXd4WnJb`

本地文档是某时间点的快照；实操常见问题文档会随运营更新，是解决新坑的第一来源。

## Goals / Non-Goals

**Goals:**
- 在 SKILL.md 与 reference-workflow.md 中固化两个飞书 URL
- 明确优先级：实操遇新问题时，先查「实操常见问题」飞书 wiki，再查主规则文档，最后查本地快照
- delta spec 记录新需求，归档时同步到主规格

**Non-Goals:**
- 不自动爬取/缓存飞书文档内容（需要时 Agent 用 WebFetch 按需读）
- 不修改本地 `docs/` 快照结构
- 不改动马良生产系统

## Decisions

### 1. 放在 SKILL.md 顶部「规则权威」区

放顶部确保 Agent 每次加载 Skill 就能看到，不会漏掉。两行 Markdown 链接即可，不展开内容（保持 Skill 简洁）。

### 2. reference-workflow.md 新增「在线权威源」小节

放 reference 而非 SKILL.md 主体，遵循渐进披露原则——只有在 Agent 需要深查时才翻 reference。

### 3. 触发时机写进 Skill

明确写「本地文档未覆盖时，用 WebFetch 打开飞书链接」，而非隐式期望 Agent 自己知道。

## Risks / Trade-offs

- [飞书 URL 需登录才可访问] → Agent 若未登录飞书，WebFetch 会报 401/403；届时告知用户手动查阅；Skill 中标注「需登录飞书账号」
- [文档 URL 若被迁移则失效] → URL 来自 raw_resource.md，后续由用户更新该文件，Skill 保持同源
