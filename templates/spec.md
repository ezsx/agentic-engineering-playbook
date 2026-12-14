**English** · [Русский](spec.ru.md)

# Specification · [outcome]

Use the [assignment skill](../.agents/skills/assign-work/SKILL.md) to link this contract. Leave implementation choices open unless a boundary requires them.

## Contract

- Owner, status and version — [decision and reference]
- User action and observable result — [before and after]
- Invariants and failure behavior — [what must hold even on failure]
- Out of scope — [explicit exclusions]

## Boundaries

| Layer, paths and logic | Decision owner | Reads / writes and owners | Allowed calls and dependencies |
| --- | --- | --- | --- |
| [area] | [role] | [data and authority] | [direction and limits] |

Identify the authoritative data source and the affected entry points. Link the architecture map from the project's active profile (see [profile format](profile.md#architecture-contract)) and describe the proposed change. Link the boundary check and include a forbidden operation below. For a design decision record the alternatives, deciding authority and reason.

## Acceptance

| Scenario and conditions | Expected observation | Evidence required |
| --- | --- | --- |
| [normal use] | [effect] | [check] |
| [failure or counterexample] | [invariant] | [check] |

Affected documentation — [sections to update and where the decision and rationale will remain available].
