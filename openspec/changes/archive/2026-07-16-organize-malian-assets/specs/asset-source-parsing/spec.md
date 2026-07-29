## ADDED Requirements

### Requirement: 解析源 Markdown 并清理格式

系统 SHALL 读取 `assets/马良平台智能拆录任务标注规则说明（05.26）.md`，去除 Markdown 转义字符，输出可读的纯 Markdown 内容。

#### Scenario: 清理转义字符

- **WHEN** 源文件包含 `\.`、`\(`、`\[` 等转义
- **THEN** 输出文件中对应字符为 `.`、`(`、`[` 等正常形式

#### Scenario: 保留文档结构

- **WHEN** 解析源文件
- **THEN** 保留全部标题层级、列表、表格及 229 处图片引用

### Requirement: 校验图片与附件引用

系统 SHALL 校验源 MD 中每张图片引用在 `assets/图片和附件/` 中存在对应文件，并生成缺失报告。

#### Scenario: 图片存在性检查

- **WHEN** MD 引用 `image42.png`
- **THEN** 校验 `assets/图片和附件/image42.png` 存在，或记录为缺失

#### Scenario: 生成校验报告

- **WHEN** 完成全部图片校验
- **THEN** 输出缺失图片列表（如有）及引用总数/存在数统计

### Requirement: 跳过视频附件

系统 SHALL NOT 在输出文档中嵌入视频播放链接；SHALL 在 README 记录被跳过的 3 个视频文件名。

#### Scenario: 视频占位处理

- **WHEN** 遇到 `视频培训.mp4`、`考核题重点必看（音量字幕）.mp4`、`拆分题块讲解-.mp4`
- **THEN** 替换为文字说明「视频已跳过，见 README」，不保留 mp4 链接
