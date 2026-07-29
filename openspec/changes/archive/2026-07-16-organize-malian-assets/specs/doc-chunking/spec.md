## ADDED Requirements

### Requirement: 按章节拆分文档

系统 SHALL 将 1893 行源文档按四大章节及学科子主题拆分为多个 Markdown 文件，单文件不超过 500 行。

#### Scenario: 操作流程独立文件

- **WHEN** 处理「（一）操作流程」章节
- **THEN** 输出 `01-operations.md`，包含挂起规则、界面介绍、三步流程、快捷键

#### Scenario: 题框规则独立文件

- **WHEN** 处理「（二）题框、回填框标注规则」
- **THEN** 输出 `02-frame-rules.md`，包含特殊题型注意、题干/回填/例题/独立答案/符号/虚线类型

#### Scenario: 分学科题型文件

- **WHEN** 处理「（三）题目类型标注原则」
- **THEN** 分别输出数学、语文、英语、理综文综参照 4 个文件

#### Scenario: 封闭性规则文件

- **WHEN** 处理「（四）回填答案封闭性规则」
- **THEN** 输出 `04-answer-closure.md`，按学科分节

### Requirement: 统一图片引用路径

系统 SHALL 将所有图片引用统一为相对于章节文件的 `assets/imageN.png` 格式。

#### Scenario: 路径重写

- **WHEN** 源 MD 引用 `图片和附件/image1.png`
- **THEN** 输出文件引用 `assets/image1.png`

### Requirement: 每文件含关键词头

系统 SHALL 在每个拆分文件顶部添加「关键词」行，列出该文件涵盖的核心术语。

#### Scenario: 操作流程关键词

- **WHEN** 生成 `01-operations.md`
- **THEN** 文件头部包含关键词：挂起、拆题、跨栏、跨页、父子级、Table键、快捷键
