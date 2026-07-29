## MODIFIED Requirements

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

## ADDED Requirements

### Requirement: Redline rule — uncertainty must surface to user

The Skill MUST define a second redline: any time the agent lacks a verifiable rule source for an action it plans to take, it SHALL stop and ask the user rather than proceeding on inference.

#### Scenario: Agent infers answer from context without a rule source

- **WHEN** the agent would assign a 题型, 封闭性, or 虚线类型 that is not clearly specified in local docs or Feishu sources
- **THEN** the agent MUST list the candidate options with their reasoning and explicitly ask the user to choose

#### Scenario: Agent cannot resolve via WebFetch either

- **WHEN** WebFetch on both Feishu URLs returns 401/403 or no relevant content
- **THEN** the agent MUST inform the user of the lookup failure, describe the uncertainty, and ask the user how to proceed
