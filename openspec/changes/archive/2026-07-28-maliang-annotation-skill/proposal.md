## Why

马良「智能拆录任务」规则已整理成文字文档，但实操节奏、检查顺序、疑难案例处理习惯主要沉淀在培训视频里。Agent 需要一份可直接加载的 Cursor Skill，才能在浏览器里按真人标注员的方式完成领取→拆题→单题标注→提交，而不是只复述规则条文。

## What Changes

- 新增项目级 Cursor Skill（建议路径 `.cursor/skills/maliang-annotation-practice/`），把视频《做题流程+讲解+实操.mp4》与配套《实操.mp4》中的流程、快捷键、检查清单、疑难处理沉淀为可执行指令
- Skill 与现有 `docs/malian-annotation-rules/` 规则文档联动：规则细节读文档，实操顺序与交互读 Skill
- 可选：将视频抽帧要点整理为 Skill 附属参考（`reference-video-notes.md`），便于后续修订，不替代主规则文档
- 不改动马良线上系统；不引入自动提交的强制脚本（提交前须人工确认）

## Capabilities

### New Capabilities

- `maliang-annotation-practice`: 定义 Agent 执行马良智能拆录实操的能力边界、三步工作流、快捷键/UI 操作约定、疑难案例处理策略，以及与规则文档、浏览器操控的协作方式

### Modified Capabilities

- （无）现有 `openspec/specs/` 下无已落地 capability 需要改需求

## Impact

- 新增：`.cursor/skills/maliang-annotation-practice/SKILL.md` 及可选参考文件
- 依赖：现有 `docs/malian-annotation-rules/`（01–04 章）、`resource_video/` 培训视频（作为 Skill 来源，不要求运行时读视频）
- 运行时：Cursor 内置浏览器（需用户先登录马良）；Agent 按 Skill 点击/拉框/核对
- 风险：误点「挂起/清空/提交」——Skill 须明确危险操作需用户确认
