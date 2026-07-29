## Why

飞书文档「马良平台智能拆录任务标注规则说明（05.26）」包含大量标注规则、操作说明和配图，但 AI 助手无法直接稳定访问飞书在线文档。需要将文档中的文字与图片提取并整理为本地可检索的结构化文档，便于后续问答、标注辅助和规则查阅；视频培训内容不在本次范围内。

## What Changes

- 从指定飞书文档 URL 提取文字内容与嵌入图片，跳过视频附件（如 `视频培训.mp4`、`考核题重点必看（音量字幕）.mp4`）
- 将提取内容按原文档章节结构整理为本地 Markdown 文档
- 下载并保存文档中的图片到本地 `assets/` 目录，Markdown 中引用相对路径
- 创建文档索引（`index.md`），支持按章节、关键词快速定位
- 保留 PDF 附件的引用说明（如「无答案教辅标注规则更新」），但不强制下载大体积二进制文件
- 在 `docs/` 目录下建立首个业务文档：`malian-annotation-rules/`

## Capabilities

### New Capabilities

- `feishu-doc-ingestion`: 从飞书文档 URL 提取文字与图片，过滤视频，输出结构化 Markdown 与本地图片资源
- `doc-search-index`: 为提取后的文档建立索引与目录结构，便于 AI 和人工快速查找

### Modified Capabilities

（无 — 本项目为新建文档库，尚无既有 spec）

## Impact

- 新增 `docs/malian-annotation-rules/` 目录及图片资源
- 新增 `docs/index.md` 总索引
- 可能需要手动辅助或浏览器访问飞书（若 API/抓取不可用时）
- 不涉及代码服务、API 或运行时依赖变更
