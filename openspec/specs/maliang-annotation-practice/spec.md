# maliang-annotation-practice Specification

## Purpose

Define how the agent performs 马良「智能拆录任务」browser practice via the project Cursor Skill, including workflow, safety, shortcuts, and difficult-case handling.

## Requirements

### Requirement: Project skill for Maliang annotation practice

The project SHALL provide a Cursor Agent Skill at `.cursor/skills/maliang-annotation-practice/` that teaches the agent how to perform 马良「智能拆录任务」in the browser, using practice workflows distilled from training videos **and linking to live Feishu rule documents** for authoritative and up-to-date guidance.

#### Scenario: Skill is discoverable for practice requests

- **WHEN** the user asks to do 马良智能拆录实操、拆题确认、单题标注、或按培训视频做题
- **THEN** the agent MUST load `maliang-annotation-practice` Skill and follow its workflow before improvising clicks

#### Scenario: Skill stays concise with progressive disclosure

- **WHEN** the agent needs subject-specific 题型 or 封闭性细节
- **THEN** the agent MUST read the corresponding file under `docs/malian-annotation-rules/` rather than relying only on SKILL.md memory

#### Scenario: Local docs do not cover the situation

- **WHEN** the agent encounters a rule or edge case not found in local `docs/malian-annotation-rules/`
- **THEN** the agent MUST consult the live Feishu 实操常见问题 wiki first, then the main rules doc, using WebFetch; if access is blocked the agent MUST inform the user and ask them to check manually

### Requirement: Live Feishu rule document references

The Skill MUST prominently reference the two authoritative live Feishu documents and instruct the agent on when to consult them online:

- **主规则文档（快照来源）**：`https://my.feishu.cn/docx/AYw5dNj2mokwoIxvyjUccuzAnnc`
- **实操常见问题（实时更新）**：`https://scnodailziot.feishu.cn/wiki/BfsSwGFO0itOuOkNinJcXd4WnJb`

Priority order: 实操常见问题 wiki > 主规则文档 > 本地 docs 快照.

#### Scenario: Agent references online docs in SKILL.md

- **WHEN** `SKILL.md` is loaded
- **THEN** both Feishu URLs MUST appear in the 规则权威 section with a note that local docs are snapshots and the Feishu sources are authoritative

#### Scenario: Agent uses WebFetch for live lookup

- **WHEN** the agent cannot resolve a rule question from local docs
- **THEN** the agent MUST attempt `WebFetch` on the 实操常见问题 URL, note if login is required, and report findings to the user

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

The Skill MUST require Cursor browser automation with login handled by the user, and MUST treat 挂起、清空、提交 as destructive actions requiring explicit user confirmation. Additionally, when the agent encounters any rule question or edge case that cannot be resolved from local docs or live Feishu sources, it MUST pause and ask the user rather than guessing.

#### Scenario: Login session missing

- **WHEN** the browser lands on the passport login page instead of the task UI
- **THEN** the agent MUST stop automation and ask the user to log in within the Cursor browser

#### Scenario: Hang-up is restricted

- **WHEN** the agent considers 挂起
- **THEN** it MUST only propose hang-up for rule-allowed cases (severe blur/tilt, wrong subject, wrong book answers/missing pages after reporting) and MUST obtain user confirmation before clicking

#### Scenario: High-risk action requires explicit user command

- **WHEN** the agent is about to click 提交任务、挂起, or 清空
- **THEN** the agent MUST stop, report its current state and intended action, and wait for the user to explicitly say "go ahead" or equivalent before clicking; the agent MUST NOT proceed based on assumed consent

#### Scenario: Uncertain rule or missing source

- **WHEN** the agent cannot find a clear rule basis in local docs, Feishu 实操常见问题, or main rules doc for a decision it is about to make
- **THEN** the agent MUST pause, state what it is uncertain about, present the available options it considered, and ask the user to decide; the agent MUST NOT execute based on its own inference

### Requirement: Redline rule — uncertainty must surface to user

The Skill MUST define a second redline: any time the agent lacks a verifiable rule source for an action it plans to take, it SHALL stop and ask the user rather than proceeding on inference.

#### Scenario: Agent infers answer from context without a rule source

- **WHEN** the agent would assign a 题型, 封闭性, or 虚线类型 that is not clearly specified in local docs or Feishu sources
- **THEN** the agent MUST list the candidate options with their reasoning and explicitly ask the user to choose

#### Scenario: Agent cannot resolve via WebFetch either

- **WHEN** WebFetch on both Feishu URLs returns 401/403 or no relevant content
- **THEN** the agent MUST inform the user of the lookup failure, describe the uncertainty, and ask the user how to proceed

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

### Requirement: Browser self-iteration — pre/post verification per critical action

For every critical browser action (clicking a 题框, associating an answer, clicking 保存/下一页/下一步), the agent SHALL follow a three-phase pattern: pre-verify → act → post-verify.

#### Scenario: Pre-verification before click

- **WHEN** the agent is about to perform a critical click
- **THEN** it MUST first call `browser_snapshot` to confirm the target ref exists and its state matches expectations (enabled, not grayed out, correct label); if not, it MUST NOT proceed and MUST apply the appropriate error recovery

#### Scenario: Post-verification after critical action

- **WHEN** a critical action has been executed
- **THEN** the agent MUST call `browser_snapshot` within 500ms to confirm the expected state change occurred (e.g. button now disabled, selection ring appeared, page advanced); if no change is detected, the agent MUST trigger error recovery

### Requirement: Browser self-iteration — three error patterns and recovery

The Skill MUST define three named error patterns with corresponding recovery procedures.

#### Scenario: Stale ref recovery

- **WHEN** a click produces no observable change and the same ref is no longer findable in a fresh snapshot
- **THEN** the agent MUST re-snapshot to obtain a fresh ref and retry the action; this MAY be attempted at most 2 times before escalating

#### Scenario: Stale view recovery

- **WHEN** the expected target ref does not appear in the snapshot (dynamic content not yet loaded)
- **THEN** the agent MUST wait 1-2 seconds and re-snapshot; this MAY be attempted at most 2 times before escalating

#### Scenario: Step drift detection

- **WHEN** after an action the current page number or question index does not match the agent's expectation
- **THEN** the agent MUST immediately stop further actions, take a screenshot, describe the discrepancy to the user, and ask how to proceed (resume from current position / skip / abort)

### Requirement: Browser self-iteration — abandon threshold and user report

When the same operation fails 3 consecutive times (across any combination of recovery attempts), the agent SHALL abandon the operation and report to the user.

#### Scenario: Abandon and report after 3 consecutive failures

- **WHEN** an operation has failed 3 consecutive times
- **THEN** the agent MUST: (1) take a screenshot, (2) describe the current page state, (3) list the steps already completed, (4) describe the exact failure location and observed symptom, and (5) ask the user to decide the next action (manual intervention / skip step / abort task)

#### Scenario: Agent does not retry after abandon

- **WHEN** the abandon threshold has been reached
- **THEN** the agent MUST NOT retry automatically; it MUST wait for explicit user instruction before resuming any browser action
