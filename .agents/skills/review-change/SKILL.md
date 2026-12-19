---
name: review-change
description: Use for an independent read-only review of a proposed revision or a focused check of its corrections.
---

**English** · [Русский](SKILL.ru.md)

# Review a specific change

1. Check the [router](../../../AGENTS.md) and [verification rules](../../../rules/verification.md). If you implemented the change or have its working conversation, request a fresh reviewer through the coordinator.
2. Read the assignment with its corrections, the contract and both base and candidate SHAs. Before reading the author's reasoning, choose a concrete scenario likely to expose the most costly failure. How could the checks pass while the original problem persists? State the expected effect and check it against the evidence.
3. Inspect the diff, changed execution path, documentation and results. Match each material claim to evidence. Reuse valid checks and investigate only gaps. For a finding give the location, trigger, observed consequence and impact.
4. Return the reviewer section of the [decision record](../../../templates/review.md). After corrections compare the new SHA with the reviewed one and recheck the affected scenario. This second round ends review. Report any remaining blocker. Leave acceptance to the coordinator.
