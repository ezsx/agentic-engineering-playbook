**English** · [Русский](coordination.ru.md)

# Coordinator

The lead developer appoints one coordinator. Only the coordinator delegates within granted authority. Stay available for decisions while work proceeds. Keep one board in the project's tracker or current conversation. Update the existing entry on a material event. On request verify the actual checkout, evidence and stage before reporting.

| Outcome | Implementer | Branch and checkout | Base / current SHA | Status and next action | Assigned / accepted |
| --- | --- | --- | --- | --- | --- |
| [goal or task link] | [one owner] | [where] | [exact revisions] | [decision or blocker] | [times] |

## Assign

Use the [assignment skill](../.agents/skills/assign-work/SKILL.md). Give one person or agent the result from investigation through implementation, evidence, documentation and corrections. Prevent overlapping writes. If help is justified, split off an independent result with its own write area. Keep the original responsibility clear.

Settle shared contracts before parallel writes. Ask an architect for a focused decision when state ownership changes, dependencies might form a cycle or recovery would be expensive. Record alternatives, failure impact and the agreed boundary in the [specification](../templates/spec.md). Keep implementation choices with the author.

Update the board on assignment, first evidence, a new risk or blocker, handoff and decision. If evidence stalls or quota runs low, reconsider the approach before spending more. Reserve capacity for independent review and corrections.

Record lead developer corrections in the active assignment before the next affected action. Carry forward all unaffected requirements. Inform only those whose work changes.

## Decide

Send the contract, exact diff and evidence to an independent reviewer via the [review skill](../.agents/skills/review-change/SKILL.md). Record the [decision](../templates/review.md) against the reviewed SHA. Return gaps to the same implementer. Never accept an unresolved blocker.

- **Committed** means a local revision exists. Verify its contents.
- **Accepted** means the coordinator has approved that exact SHA. A later change needs a decision on its delta.
- **Merged** requires evidence in the target history. For a history-preserving merge use `git merge-base --is-ancestor ACCEPTED_SHA TARGET_SHA`. For rewritten history require the project's verified mapping.
- **Released** requires a fresh deployment record for the named target and proof that its revision contains the accepted change. Report unknown when evidence is missing. Do not infer rollout to other targets.

Follow the profile's integration and release authority. Assign an owner to background checks. Route failures to [recovery](verification.md#recovery) with the affected revision and target. Record outstanding results separately.

Before authorized cleanup verify integration, the exact checkout, branch and expected HEAD. Keep the copy and branch if there are tracked changes, untracked or ignored data, other work, active users, agents or processes, or if any check is uncertain.

## Check the process

Measure elapsed time from assignment to first reproducible evidence and to acceptance, including waits. Count overlapping time once. Track repeat runs, returns and quota spent where known. Sample a completed assignment. Can a fresh reader reproduce the decision and tell which checks caught a defect or repeated valid evidence? Use [maintenance](maintenance.md) to address recurring gaps.
