## ADDED Requirements

### Requirement: Project skill for Maliang annotation practice

The project SHALL provide a Cursor Agent Skill at `.cursor/skills/maliang-annotation-practice/` that teaches the agent how to perform 马良「智能拆录任务」in the browser, using practice workflows distilled from training videos and linking to `docs/malian-annotation-rules/` for detailed rules.

#### Scenario: Skill is discoverable for practice requests

- **WHEN** the user asks to do 马良智能拆录实操、拆题确认、单题标注、或按培训视频做题
- **THEN** the agent MUST load `maliang-annotation-practice` Skill and follow its workflow before improvising clicks

#### Scenario: Skill stays concise with progressive disclosure

- **WHEN** the agent needs subject-specific 题型 or 封闭性细节
- **THEN** the agent MUST read the corresponding file under `docs/malian-annotation-rules/` rather than relying only on SKILL.md memory

### Requirement: Three-step annotation workflow

The Skill MUST define the end-to-end workflow: claim/open task → step 1 拆分题块 → step 2 单题标注 → step 3 提交任务, matching the Maliang UI progress steps.

#### Scenario: Step 1 page sweep before next

- **WHEN** the agent is on 拆分题块
- **THEN** it MUST inspect each page in the package (typically 10 pages), verify 题框 completeness and 答案关联 / 父子 / 跨栏 / 跨页 relations, fix missing boxes, and only proceed when 「下一步」 is enabled

#### Scenario: Step 2 per-question confirmation

- **WHEN** the agent is on 单题标注
- **THEN** it MUST confirm for each non-gray question: 虚线类型、章节、题型、回填区域与答案、封闭性；gray（置灰）questions MUST be clicked to acknowledge and skipped for editing

#### Scenario: Submit only after both steps

- **WHEN** steps 1 and 2 are complete
- **THEN** the agent MUST ask the user before clicking 提交任务

### Requirement: Browser operation safety

The Skill MUST require Cursor browser automation with login handled by the user, and MUST treat 挂起、清空、提交 as destructive actions requiring explicit user confirmation.

#### Scenario: Login session missing

- **WHEN** the browser lands on the passport login page instead of the task UI
- **THEN** the agent MUST stop automation and ask the user to log in within the Cursor browser

#### Scenario: Hang-up is restricted

- **WHEN** the agent considers 挂起
- **THEN** it MUST only propose hang-up for rule-allowed cases (severe blur/tilt, wrong subject, wrong book answers/missing pages after reporting) and MUST obtain user confirmation before clicking

### Requirement: Shortcut and checklist guidance

The Skill MUST document primary shortcuts and a per-page / per-question checklist aligned with training practice (题框 T、答案 A、子题 S、父子 F、跨栏/跨页、回填 R、Tab 切换、Shift 多选关联), preferring on-screen button labels when keys differ.

#### Scenario: Missing question box

- **WHEN** a page has an unlabeled question that should be boxed
- **THEN** the agent MUST use 题框(T) to draw the box, associate the correct answer, and apply 父子/跨栏/跨页 relations as required

#### Scenario: Answer association check

- **WHEN** a question box is selected in step 1
- **THEN** the agent MUST verify independent answers are complete and not duplicated before moving on

### Requirement: Difficult-case handling from training video

The Skill (or its reference file) MUST encode high-priority difficult cases emphasized in training, including at least: 残题虚线类型、答案框无法删除、重复数据需回第一步重标、题干从左到右从上到下顺序、连线题约束、跨页后半部分也要选择题型、目录前内容不录入、置灰跳过、橘色框可改.

#### Scenario: Duplicate annotation data

- **WHEN** duplicate data appears
- **THEN** the agent MUST return to step 1, delete the involved boxes, and re-annotate rather than only patching step 2 fields

#### Scenario: Incomplete stem across pages

- **WHEN** a stem is incomplete / residual
- **THEN** the agent MUST still box and backfill as required and set 虚线类型 to 残题 when applicable
