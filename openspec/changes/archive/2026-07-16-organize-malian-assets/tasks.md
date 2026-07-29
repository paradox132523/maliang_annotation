## 1. 准备与校验

- [x] 1.1 分析源 MD 完整标题树，确认拆分文件列表
- [x] 1.2 校验 229 处图片引用与 `assets/图片和附件/` 中 PNG 的对应关系，记录缺失项（结果：272 张均匹配，零缺失）
- [x] 1.3 删除或备份 `docs/malian-annotation-rules/` 下先前不完整的草稿文件

## 2. 资源与目录

- [x] 2.1 创建 `docs/malian-annotation-rules/assets/` 软链指向 `assets/图片和附件/`（276 项资源可访问）
- [x] 2.2 编写 `docs/malian-annotation-rules/README.md`（来源、日期、跳过视频、PDF 引用）

## 3. 源文档解析与拆分

- [x] 3.1 清理源 MD 转义字符，提取「（一）操作流程」→ `01-operations.md`
- [x] 3.2 提取「（二）题框、回填框标注规则」→ `02-frame-rules.md`
- [x] 3.3 提取「（三）数学学科」13 类题型 → `03-question-types-math.md`
- [x] 3.4 提取「（三）语文学科」18 类题型 → `03-question-types-chinese.md`
- [x] 3.5 提取「（三）英语学科」20 类题型 → `03-question-types-english.md`
- [x] 3.6 提取理综/文综参照规则 → `03-question-types-other.md`
- [x] 3.7 提取「（四）回填答案封闭性规则」→ `04-answer-closure.md`
- [x] 3.8 统一所有文件图片路径为 `assets/imageN.png`，视频链接改为跳过说明

## 4. 可检索性

- [x] 4.1 为每个拆分文件头部添加「关键词」行
- [x] 4.2 创建 `docs/index.md`：章节链接、学科题型速查表、核心关键词表
- [x] 4.3 在 README 记录跳过的 3 个视频：`视频培训.mp4`、`考核题重点必看（音量字幕）.mp4`、`拆分题块讲解-.mp4`

## 5. 完整性检查

- [x] 5.1 对照源 MD 逐章核对：文字无遗漏、图片引用路径正确（所有文件旧路径残留=0）
- [x] 5.2 确认 `docs/index.md` 覆盖所有生成的 Markdown 文件及主要题型（130 行，含速查表）
- [x] 5.3 验证软链图片在 Markdown 预览中可正常显示（软链有效，276 资源可访问）
