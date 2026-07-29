## ADDED Requirements

### Requirement: 建立文档总索引

系统 SHALL 创建 `docs/index.md` 作为所有本地文档的入口索引。

#### Scenario: 索引包含马良标注规则

- **WHEN** 马良标注规则文档提取完成
- **THEN** `docs/index.md` 包含该文档的标题、简介和章节链接列表

### Requirement: 章节可导航

系统 SHALL 在索引中为每个 Markdown 章节提供相对路径链接，支持一键跳转。

#### Scenario: 操作流程章节链接

- **WHEN** 用户或 AI 打开 `docs/index.md`
- **THEN** 可通过链接直接跳转到「操作流程」对应 Markdown 文件

### Requirement: 关键词索引

系统 SHALL 在 `docs/index.md` 或各章节文件头部提供关键词表，覆盖核心业务术语。

#### Scenario: 挂起规则可检索

- **WHEN** 搜索关键词「挂起」
- **THEN** 索引或章节文件中有指向「操作流程 - 挂起规则」的链接或说明

#### Scenario: 标注字段可检索

- **WHEN** 搜索「独立答案」「虚线类型」「封闭性标签」等术语
- **THEN** 能找到对应章节或段落的位置

### Requirement: 单文件长度可控

系统 SHALL 将长文档按章节拆分为多个 Markdown 文件，每个文件聚焦单一主题，便于 AI 按需加载。

#### Scenario: 拆分长章节

- **WHEN** 某一章节内容超过 200 行或包含多个独立主题
- **THEN** 拆分为多个文件并在索引中分别列出
