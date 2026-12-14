**English** · [Русский](coordination.ru.md)

# Coordinator

The owner appoints one coordinator. Stay available for decisions while work proceeds. Keep one board in the project's tracker or current conversation. Update the existing entry on a material event. On request verify the actual checkout, evidence and stage before reporting.

| Outcome | Implementer | Branch and checkout | Base / current SHA | Status and next action | Assigned / accepted |
| --- | --- | --- | --- | --- | --- |
| [goal or task link] | [one owner] | [where] | [exact revisions] | [decision or blocker] | [times] |

## Assign

Use the [assignment skill](../.agents/skills/assign-work/SKILL.md). Give one person or agent the result from investigation through implementation, evidence, documentation and corrections. Prevent overlapping writes. If help is justified, split off an independent result with its own write area. Keep the original responsibility clear.

Record owner corrections in the active assignment before the next affected action. Carry forward all unaffected requirements. Inform only those whose work changes.

## Decide

Send the contract, exact diff and evidence to an independent reviewer via the [review skill](../.agents/skills/review-change/SKILL.md). Record the [decision](../templates/review.md) against the reviewed SHA. Return gaps to the same implementer. Never accept an unresolved blocker.

- **Committed** means a local revision exists. Verify its contents.
- **Accepted** means the coordinator has approved that exact SHA. A later change needs a decision on its delta.
- **Merged** requires evidence in the target history. For a history-preserving merge use `git merge-base --is-ancestor ACCEPTED_SHA TARGET_SHA`. For rewritten history require the project's verified mapping.
- **Released** requires a fresh deployment record for the named target and proof that its revision contains the accepted change. Report unknown when evidence is missing. Do not infer rollout to other targets.

Follow the profile's release authority. Measure elapsed time from assignment to acceptance including waits and corrections. Count overlapping work once.

## Maintain the rules

After a failure, follow [recovery](verification.md#recovery). Improve the one instruction or tool that would have prevented it. Keep translations aligned. The coordinator may clarify wording and improve tooling within current authority. Get owner approval for changes to permissions, mandatory stages, restrictions, acceptance, safety or release policy.
