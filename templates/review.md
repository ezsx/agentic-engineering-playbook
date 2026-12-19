**English** · [Русский](review.ru.md)

# Independent review and acceptance

Use the [review skill](../.agents/skills/review-change/SKILL.md) and the [coordinator's decision rules](../rules/coordination.md#decide). One comment can hold the full record.

## Reviewer

- Goal and contract / base and reviewed SHA — [references]
- Main risk and counterexample — [conditions, action and expected effect]
- Observation and evidence — [source location, command or existing result and its limits]
- Findings by impact — [blocker and reproducible consequence, or none]
- Recommendation — [accept / return, reason and remaining uncertainty]
- Correction check if needed — [new SHA, delta and result on the same scenario]

## Coordinator

- Technical readiness — [ready / blockers]
- Original goal — [met / missed / unproven, comparison and evidence]
- Decision — [accepted SHA and scope / blocked and what would resolve it, lead developer's agreement for any partial acceptance or release]
- Assigned / first evidence / accepted — [timestamps and elapsed times]
- Review rounds, returns, repeated runs and quota — [counts, causes and known cost]
- Next action and owner — [return for correction, integrate or stop]
- Integration and release if applicable — [separate target, revision and proof for each]
