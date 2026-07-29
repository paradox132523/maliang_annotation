# 马良规则问题路由

> 用法：后续遇到问题，先按“问题意图”命中一个入口，再去对应文件细查，减少全库搜索。

## 一、先判断你在问什么

| 如果问题属于... | 先看这里 | 常见关键词 |
|---|---|---|
| 挂起、提交、置灰、橘色框、跨页、父子级、快捷键 | [`malian-annotation-rules/01-operations.md`](./malian-annotation-rules/01-operations.md) | 挂起、置灰、橘色框、跨页、跨栏、父子级、提交 |
| 题框、回填框、独立答案、例题、特殊符号、虚线类型、无答案怎么处理 | [`malian-annotation-rules/02-frame-rules.md`](./malian-annotation-rules/02-frame-rules.md) | 回填框、独立答案、虚线类型、略略略、圈选题回填、连线题无答案 |
| 数学题型怎么判、怎么回填 | [`malian-annotation-rules/03-question-types-math.md`](./malian-annotation-rules/03-question-types-math.md) | 口算、计算、解答、作图、证明、图表、听算 |
| 语文题型怎么判、怎么回填 | [`malian-annotation-rules/03-question-types-chinese.md`](./malian-annotation-rules/03-question-types-chinese.md) | 默写、文言文、改写、改错、预习、作文、阅读 |
| 英语题型怎么判、怎么回填 | [`malian-annotation-rules/03-question-types-english.md`](./malian-annotation-rules/03-question-types-english.md) | 完形、补全对话、连词成句、首字母、选词、句型转换、听力 |
| 封闭属性怎么选 | [`malian-annotation-rules/04-answer-closure.md`](./malian-annotation-rules/04-answer-closure.md) | 封闭、语义一致、有限答案、符合常理、相互制约、完全开放 |

## 二、按提问模板直达

### 1. “这个题该不该挂起/提交？”
- 先看：[`01-operations.md`](./malian-annotation-rules/01-operations.md)
- 优先定位：
  - `挂起`
  - `置灰题目框说明`
  - `橘色框说明`

### 2. “这个题框/答案框怎么拉？”
- 先看：[`02-frame-rules.md`](./malian-annotation-rules/02-frame-rules.md)
- 优先定位：
  - `2、题干标注标准`
  - `3、回填框标注标准`
  - `5、独立答案关联标准`
  - `7、题目虚线类型标注标准`

### 3. “这个题属于什么题型？”
- 先先判学科，再进对应题型文件：
  - 数学 → [`03-question-types-math.md`](./malian-annotation-rules/03-question-types-math.md)
  - 语文 → [`03-question-types-chinese.md`](./malian-annotation-rules/03-question-types-chinese.md)
  - 英语 → [`03-question-types-english.md`](./malian-annotation-rules/03-question-types-english.md)

### 4. “这个题答案该怎么回填？”
- 先判是否是通用规则：
  - 圈选题、连线题、无答案处理、虚线类型 → [`02-frame-rules.md`](./malian-annotation-rules/02-frame-rules.md)
- 再判是否是学科题型细则：
  - 数学/语文/英语 → 对应 `03-question-types-*.md`

### 5. “这个题封闭属性选什么？”
- 直接看：[`04-answer-closure.md`](./malian-annotation-rules/04-answer-closure.md)
- 再按学科定位：
  - 数学
  - 语文（政史地同规则）
  - 英语
  - 理化生

## 三、高频问题直达表

| 问题 | 直达位置 |
|---|---|
| 什么时候能挂起 | [`01-operations.md`](./malian-annotation-rules/01-operations.md) → `有关“挂起”操作` |
| 整包置灰怎么处理 | [`01-operations.md`](./malian-annotation-rules/01-operations.md) → `置灰题目框说明` |
| 橘色框要不要改 | [`01-operations.md`](./malian-annotation-rules/01-operations.md) → `橘色框说明` |
| 连线题无答案怎么做 | [`02-frame-rules.md`](./malian-annotation-rules/02-frame-rules.md) → `连线题` |
| 圈选题一个符号/多个符号怎么回填 | [`02-frame-rules.md`](./malian-annotation-rules/02-frame-rules.md) → `圈选题` |
| 多个回填框但只填部分怎么处理 | [`02-frame-rules.md`](./malian-annotation-rules/02-frame-rules.md) → `回填答案需要回填空格时` |
| 化简求值怎么回填 | [`03-question-types-math.md`](./malian-annotation-rules/03-question-types-math.md) → `特殊：化简求值` |
| 作图题怎么回填 | [`03-question-types-math.md`](./malian-annotation-rules/03-question-types-math.md) → `（8）作图题` |
| 证明题怎么回填 | [`03-question-types-math.md`](./malian-annotation-rules/03-question-types-math.md) → `（10）证明题` |
| 听力题没答案怎么办 | [`03-question-types-english.md`](./malian-annotation-rules/03-question-types-english.md) → `（19）听力` |
| 阅读理解/材料题小题要不要带大题型 | 对应学科 `03-question-types-*.md` 文件开头的通用原则 |
| 封闭和语义一致怎么区分 | [`04-answer-closure.md`](./malian-annotation-rules/04-answer-closure.md) → 顶部标签定义表 |
| 证明题属于什么封闭属性 | [`04-answer-closure.md`](./malian-annotation-rules/04-answer-closure.md) → `有限答案（答案不唯一，可穷举）` |
| 连线/配对属于什么封闭属性 | [`04-answer-closure.md`](./malian-annotation-rules/04-answer-closure.md) → 各学科 `封闭` 示例 |

## 四、后续提问建议

如果你发题目时顺手带一个入口词，我会更快命中：

- `挂起：` ...
- `题型：` ...
- `回填：` ...
- `封闭属性：` ...
- `数学/语文/英语：` ...

例如：
- `封闭属性：这道组词题选什么？`
- `回填：连线题无答案怎么做？`
- `题型：英语阅读理解子题要不要带阅读理解？`
