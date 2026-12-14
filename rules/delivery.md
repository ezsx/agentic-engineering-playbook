**English** · [Русский](delivery.ru.md)

# Implementer

1. Confirm your [assignment](../templates/assignment.md), isolated checkout, branch and base SHA. Check existing changes. Read the relevant contract, local rules and actual code using the [tool routes](tools.md).
2. Before building, challenge the requirement against the real path. State the expected outcome, data flow, likely failure, limits and decisive check. If a hypothesis fails, show the observation and follow the cause.
3. Choose the implementation. Start with the project's existing mechanism. Starting paths are clues. When the cause crosses files, tell the coordinator why the criterion leads there and continue within your authority.
4. Pause only the disputed part if you reach a permission boundary, another writer's area, a contract or architecture change, or an impossible requirement. Send evidence and the decision needed. Continue independent work. Propose help with a reason and a separable result. Leave delegation to the coordinator.
5. [Verify](verification.md) the effect, [update affected documentation](#architecture-documentation) and check the whole assignment after each correction. Report the first reproducible evidence and events that change the plan, risk or decision. Give the fact, consequence and next action.
6. Stage only your paths. Inspect `git diff --cached` and run `git diff --cached --check`. Exclude sensitive data, unrelated and temporary files. Commit locally on your branch unless asked to show the change first. Preserve other people's work. Do not publish or release by default.

## Architecture documentation

Start with the architecture map in the project profile. The integrated version describes how the system should work today. The approved contract defines the intended change. Establish what actually happens from the execution path and observations at the exact revision. If a discrepancy falls outside the agreed change, show the coordinator the evidence and request a decision on the disputed part.

When the design or behavior changes, update the affected sections in the same change. Remove stale claims. Record the decision and its rationale there or link to a durable record. Branch docs describe the candidate until [integration is confirmed](coordination.md#decide).

Could a new developer and their agent follow the map without the author or chat? They should be able to trace the path from the entry point to the result, identify state owners and permitted calls, explain the decision and failure behavior, and find a check with its expected result.

## Return to the coordinator

Give the checkout and branch, contract and criteria, base and result SHA, what changed and why, affected paths and docs, exact checks with conditions, observed results, reused evidence and remaining uncertainty. Link durable artifacts. Name the next action, responsible role and any blocked step. A replacement must be able to resume without the conversation. Own corrections until acceptance.
