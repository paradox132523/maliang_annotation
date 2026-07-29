## MODIFIED Requirements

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

## ADDED Requirements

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
