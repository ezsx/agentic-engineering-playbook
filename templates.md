**English** · [Русский](templates.ru.md)  |  [Home](README.md) · [Worked example](example.md)

# Copyable templates

Use a block where you already track work. Replace the brackets and omit irrelevant fields. A small change can fit in one comment.

## Project rules for AGENTS.md

```markdown
## How we work

- The coordinator assigns one implementer through review and corrections.
  Only the coordinator may bring in other agents.
- Challenge unclear requirements with a failing scenario before coding.
- Follow the cause within scope. Report discoveries that change the plan.
  Pause only the part that crosses ownership, contracts or permissions.
- Hand over a reproducible check and its limits. Reuse valid evidence.
- Review independently in a fresh context. Match scrutiny to risk.
- Stop affected work on failure. Fix the cause and update the existing check.

## Local constraints

- Decision owner and coordinator — [names or roles]
- Read areas / write areas / protected areas — [paths or resources]
- Local setup and smallest useful check — [commands and expected result]
- Required docs and checks — [paths and conditions]
- Release authority and recovery limits — [who, scope, restrictions]
```

## Task contract

```text
Outcome for the user —
Decision owner / coordinator / implementer —
May read / may change / out of scope —
Docs affected —
What must always hold —
Most costly plausible failure —
Challenge before building / decision —
Acceptance inputs and expected observations —
Agreed at —
```

Describe observable behavior. Leave the choice of data structures and file layout to the implementer unless the project already constrains them.

## Assignment from coordinator to implementer

Give this to someone opening the project for the first time. For a small task, link to the [contract](#task-contract) once and fill in only the missing details.

```text
Goal and agreed contract —
Starting revision / entry points / first command —
Decision owner / implementer / boundaries and stop conditions —
Acceptance cases and expected results —
What to return and to whom —
```

## Handoff to review

```text
Contract and exact revision —
Changed behavior and affected paths —
Starting state and prerequisites —
Command / expected / observed / exit code —
Evidence still valid because —
Unverified risks and next decision —
```

A reader should be able to start here without a chat transcript. Keep outputs short and remove sensitive data.

## Independent review

```text
Revision and risk under review —
Counterexample that could disprove the result —
Expected / observed / evidence location —
Remaining uncertainty —
Accept or return to implementer / reason —
```

Choose the counterexample before reading the author's reasoning. If it exposes a gap, ask for the smallest check that resolves it.

## Decision

```text
Accepted revision and scope / or blocked condition —
Acceptance time / elapsed since agreement —
Release authority / target / scope —
Proceed if / stop if —
Recovery action / who verifies recovery / evidence —
```

Acceptance covers only the named scope. A release needs its own authority. Mark release fields inapplicable for a local exercise.

## Improve the process

```text
Missed failure → cause → existing check or rule to change → proof it now catches the failure
Decision owner and approval if required —
```

The coordinator can refine wording or tools within current policy. Get project owner approval before changing authority, required steps, safety controls or release rules.
