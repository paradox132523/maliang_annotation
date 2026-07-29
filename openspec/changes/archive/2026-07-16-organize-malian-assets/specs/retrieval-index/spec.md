## ADDED Requirements

### Requirement: 建立文档总索引

系统 SHALL 创建 `docs/index.md` 作为马良标注规则知识库的入口。

#### Scenario: 索引包含章节链接

- **WHEN** 文档拆分完成
- **THEN** `docs/index.md` 列出所有章节文件及简介

### Requirement: 学科题型速查表

系统 SHALL 在索引中提供学科→题型→文件位置的速查表，覆盖源文档全部题型（数学 13、语文 18、英语 20 等）。

#### Scenario: 按题型定位

- **WHEN** 用户或 AI 查询「数学口算题标注规则」
- **THEN** 索引指向 `03-question-types-math.md` 中口算题章节

#### Scenario: 按封闭性定位

- **WHEN** 查询「语文封闭性 语义一致即可」
- **THEN** 索引指向 `04-answer-closure.md` 对应学科与封闭性类型

### Requirement: 核心关键词表

系统 SHALL 在索引中维护核心术语表，覆盖操作流程与标注字段相关词汇。

#### Scenario: 术语可检索

- **WHEN** 搜索「独立答案」「虚线类型」「置灰题目」「橘色框」
- **THEN** 索引提供对应章节文件链接

### Requirement: README 元信息

系统 SHALL 在 `docs/malian-annotation-rules/README.md` 记录源文件路径、整理日期、跳过视频列表、PDF 引用。

#### Scenario: 记录来源

- **WHEN** 整理完成
- **THEN** README 标明源为 `assets/马良平台智能拆录任务标注规则说明（05.26）.md`
