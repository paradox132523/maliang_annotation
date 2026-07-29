## Why

现有 Skill（`maliang-annotation-practice`）的规则索引只指向本地 `docs/` 文档快照，而运营方维护着两个**实时更新**的飞书权威源：①官方规则文档、②实操常见问题（QA）。Agent 实操时若遇到本地文档未覆盖的新规则或疑难，会无从查起；需要将这两个活链接固定进 Skill，并在 reference 里明确何时应该在线查阅。

## What Changes

- 在 `SKILL.md` 顶部「规则权威」区新增飞书活文档两条链接，标注「实时更新，本地文档为快照」
- 在 `reference-workflow.md` 补一节「在线权威源」，列明两个 URL 及使用场景
- `raw_resource/raw_resource.md` 中的链接已固化到 Skill，后续无需再手动查 raw_resource

## Capabilities

### New Capabilities

（无新 capability，均为对现有 Skill 的内容修改）

### Modified Capabilities

- `maliang-annotation-practice`：在 SKILL.md 与 reference-workflow.md 中新增「在线权威源」引用，要求遇到本地文档未覆盖场景时主动查阅飞书原文

## Impact

- 仅修改 `.cursor/skills/maliang-annotation-practice/SKILL.md` 与 `reference-workflow.md`
- 同步更新 `openspec/specs/maliang-annotation-practice/spec.md` 中的对应需求（delta spec）
- 无代码/依赖变更
