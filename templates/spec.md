**English** · [Русский](spec.ru.md)

# Specification · [outcome]

Use the [assignment skill](../.agents/skills/assign-work/SKILL.md) to link this contract. Leave implementation choices open unless a boundary requires them.

## Contract

- Owner, status and version — [decision and reference]
- User action and observable result — [before and after]
- Invariants and failure behavior — [what must hold even on failure]
- Out of scope — [explicit exclusions]

## Boundaries

| Component and location | Decision owner | Reads / writes and owners | Allowed calls and dependencies |
| --- | --- | --- | --- |
| [area] | [role] | [data and authority] | [direction and limits] |

## Acceptance

| Scenario and conditions | Expected observation | Evidence required |
| --- | --- | --- |
| [normal use] | [effect] | [check] |
| [failure or counterexample] | [invariant] | [check] |

Affected documentation — [paths and updates]. Record significant decisions with a short reason.
