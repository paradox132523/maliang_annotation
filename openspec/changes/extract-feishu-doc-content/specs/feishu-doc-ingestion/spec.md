## ADDED Requirements

### Requirement: 从飞书 URL 提取文字内容

系统 SHALL 从指定飞书文档 URL 提取全部可见文字内容，并按原文章节层级输出为 Markdown 文件。

#### Scenario: 提取操作流程章节

- **WHEN** 处理飞书文档 `https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc`
- **THEN** 生成包含「（一）操作流程」及「挂起」相关 6 条规则的 Markdown 文件

#### Scenario: 提取界面功能介绍

- **WHEN** 处理同一飞书文档
- **THEN** 生成包含「拆题结果确认」和「单题标注确认」说明的 Markdown 文件

### Requirement: 提取并本地化图片

系统 SHALL 下载文档中嵌入的图片到 `docs/malian-annotation-rules/assets/`，并在 Markdown 中以相对路径引用。

#### Scenario: 保存界面截图

- **WHEN** 文档中包含界面功能介绍相关截图
- **THEN** 图片保存为 `assets/img-NNN.<ext>` 并在对应章节 Markdown 中引用

#### Scenario: 图片命名可追溯

- **WHEN** 保存任意图片
- **THEN** 文件名使用递增序号前缀，并在 Markdown 图片 alt 文本中描述图片内容

### Requirement: 跳过视频内容

系统 SHALL NOT 下载、转录或嵌入视频文件；SHALL 在 README 中记录被跳过的视频列表。

#### Scenario: 跳过培训视频

- **WHEN** 遇到 `视频培训.mp4` 或 `考核题重点必看（音量字幕）.mp4`
- **THEN** 不创建任何视频文件或 embed 标签，仅在 README 的「已跳过内容」节列出文件名

### Requirement: 保留文档元信息

系统 SHALL 在 `docs/malian-annotation-rules/README.md` 中记录来源 URL、文档标题、提取日期和版本标注（05.26）。

#### Scenario: 记录来源

- **WHEN** 完成文档提取
- **THEN** README 包含飞书原文链接 `https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc` 和标题「马良平台智能拆录任务标注规则说明（05.26）」

### Requirement: PDF 附件引用

系统 SHALL 对 PDF 附件保留文件名与原文链接引用；若 PDF 含关键规则文字，SHALL 摘录文字摘要到对应章节。

#### Scenario: 无答案教辅规则 PDF

- **WHEN** 遇到 `马良标注关于无答案教辅标注规则更新(1).pdf`
- **THEN** 在「特殊题型无答案处理方法」章节保留 PDF 引用，并尽可能摘录可检索文字
