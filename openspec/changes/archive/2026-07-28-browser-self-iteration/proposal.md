## Why

Agent 在马良平台执行浏览器自动化时，依赖 `browser_snapshot` 无障碍树 + 截图进行判断，存在以下已知错误来源：

- 动态内容（题框拉取、弹层）在 snapshot 时尚未就绪，导致判断基于过期视图
- ref 句柄在页面局部刷新后失效，点击落空
- 无障碍树有时与实际渲染不一致（如置灰题仍有 ref 但点击无效）
- 多步操作链中，前一步的副作用（如自动跳题）未被捕获，导致后续步骤错位

当前 Skill 对错误发生后没有显式的「发现 → 确认 → 修正 → 再次验证」流程，Agent 出错后往往继续执行导致累积错误。

## What Changes

在 `maliang-annotation-practice` Skill 中建立**浏览器自迭代规范**，包含：

1. **操作前核验**：每次执行前先 snapshot 确认目标元素存在且状态符合预期，再操作
2. **操作后验证**：每次关键操作后再次 snapshot/截图，确认结果与预期一致
3. **出错识别与自纠**：定义三类常见错误模式及标准纠偏流程，最多重试 N 次
4. **放弃上报**：连续失败超过阈值时，停止操作并向用户汇报——包括：当前页面状态截图描述、已完成的步骤、出错的精确位置和现象

## Capabilities

### New Capabilities

（无）

### Modified Capabilities

- `maliang-annotation-practice`：在 SKILL.md 和 reference-workflow.md 中新增「浏览器自迭代」章节，规定操作前核验、操作后验证、错误识别/纠偏流程和放弃阈值

## Impact

- `.cursor/skills/maliang-annotation-practice/SKILL.md`：新增「浏览器自迭代」章节
- `.cursor/skills/maliang-annotation-practice/reference-workflow.md`：新增「常见错误模式与纠偏」参考表
