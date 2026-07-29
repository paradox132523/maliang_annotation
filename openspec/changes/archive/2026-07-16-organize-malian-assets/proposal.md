## Why

用户已在 `assets/` 目录放入完整的马良标注规则 Markdown（约 1893 行、229 处图片引用、272 张 PNG）及附件，但当前为单文件长文档，含转义字符、中文路径，且与先前未完成的 `docs/malian-annotation-rules/` 草稿不一致。需要将其整理为按主题拆分、带关键词索引、图片路径统一的本地知识库，以便后续基于规则文档进行问答与标注辅助。

## What Changes

- 解析 `assets/马良平台智能拆录任务标注规则说明（05.26）.md`，清理转义字符（如 `\.`、`\(`）和格式噪音
- 按四大章节及子主题拆分为多个 Markdown 文件，写入 `docs/malian-annotation-rules/`
- 统一图片引用路径，将 `assets/图片和附件/` 中的图片映射到 `docs/malian-annotation-rules/assets/`
- 建立 `docs/index.md` 总索引：章节目录、学科/题型速查表、关键词映射
- 跳过视频附件（3 个 mp4），在 README 中记录；PDF 保留引用说明
- 校验 229 处图片引用与 272 张 PNG 的对应关系，标记缺失项
- 替换/合并先前不完整的 `docs/malian-annotation-rules/` 草稿文件

## Capabilities

### New Capabilities

- `asset-source-parsing`: 解析本地 assets 源 Markdown，清理格式、校验图片与附件引用
- `doc-chunking`: 按章节/学科/题型将长文档拆分为可独立加载的 Markdown 文件
- `retrieval-index`: 建立总索引、关键词表、学科题型速查，支持 AI grep 与按需检索

### Modified Capabilities

（无 — 本项目尚无既有 main spec）

## Impact

- 新增/更新 `docs/malian-annotation-rules/` 下约 15–25 个 Markdown 文件
- 新增 `docs/malian-annotation-rules/assets/`（图片软链或复制自 `assets/图片和附件/`）
- 新增 `docs/index.md`
- `assets/` 保持为原始导入目录，不删除
- 不涉及运行时服务或 API
