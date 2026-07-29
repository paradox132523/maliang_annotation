## ADDED Requirements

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
