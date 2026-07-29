## 1. Skill 骨架

- [x] 1.1 创建目录 `.cursor/skills/maliang-annotation-practice/`
- [x] 1.2 编写 `SKILL.md` frontmatter（`name`、第三人称 `description` 含触发词：马良、智能拆录、拆题、单题标注、做题实操；允许自动触发）
- [x] 1.3 在 `SKILL.md` 写入三步工作流总览与危险操作确认规则（挂起/清空/提交）

## 2. 实操流程与检查清单

- [x] 2.1 写入领取/打开任务、浏览器登录态处理约定
- [x] 2.2 写入第一步「拆分题块」逐页检查清单（题框完整、答案关联、父子/跨栏/跨页、补框 T、Tab 切换）
- [x] 2.3 写入第二步「单题标注」逐题检查清单（虚线类型、章节、题型、回填 R、封闭性、置灰/橘色框）
- [x] 2.4 写入第三步提交前确认与「下一步」启用条件说明
- [x] 2.5 写入快捷键表（以界面按钮括号为准，对照 `01-operations.md`）

## 3. 视频疑难与参考文件

- [x] 3.1 新建 `reference-workflow.md`，整理视频《做题流程+讲解+实操.mp4》+《实操.mp4》的流程节点与高优疑难案例决策表
- [x] 3.2 在 `SKILL.md` 用链接指向 `reference-workflow.md` 与 `docs/malian-annotation-rules/` 各章
- [x] 3.3 核对疑难条目至少覆盖：残题、答案框删不掉、重复数据回第一步、题干顺序、连线题、跨页后半选题型、目录前不录、置灰跳过

## 4. 收尾与校验

- [x] 4.1 确认 `SKILL.md` 正文少于 500 行、术语一致、无把完整题型细则复制进 Skill
- [x] 4.2 删除或注明空 change `openspec/changes/maliang-annotation-practice-skill`，避免与本 change 混淆
- [x] 4.3 用一次马良已登录会话按 Skill 走通「打开任务 → 检查第 1 页题框」冒烟（不强制提交）
