## Why

在马良智能拆录实操中，Agent 有时会在规则模糊或无来源支撑的情况下自行判断执行，导致误提交、误挂起等不可逆操作。需要明确建立「红线准则」，将高危操作的控制权归还用户，同时规范 Agent 对不确定内容的处理方式。

## What Changes

- 在 `maliang-annotation-practice` Skill 中强化并显式化以下红线规则：
  1. **提交任务、挂起、清空**等高危操作：Agent 不得自行点击，必须停下、汇报状态，由用户明确指令后才能执行
  2. **不确定或无规则来源**的内容：Agent 不得自行推断后执行，必须暂停并向用户提问，附上不确定点和可选方案
- 在 `reference-workflow.md` 中补充红线违规场景及正确应对示例

## Capabilities

### New Capabilities

（无新 Capability）

### Modified Capabilities

- `maliang-annotation-practice`：在 SKILL.md 和 reference-workflow.md 中新增/强化红线准则要求，将上述两条规则提升为强制约束（MUST），并补充正反案例

## Impact

- `.cursor/skills/maliang-annotation-practice/SKILL.md`：调整「危险操作」段并补充「不确定内容处理」规则
- `.cursor/skills/maliang-annotation-practice/reference-workflow.md`：新增「红线准则示例」小节
