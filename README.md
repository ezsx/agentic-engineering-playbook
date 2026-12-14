**English** · [Русский](README.ru.md)

# Agentic Engineering Playbook

How do you decide whether to accept an agent's patch? Give someone who missed the conversation enough evidence to prove it wrong.

**[Set a contract](templates.md) → [Try to break it](example.md) → [Accept or stop](templates.md#decision)**

## Two-minute walkthrough

A warehouse receives the same webhook twice. Each delivery reports three units shipped. Starting with ten, how many should remain?

Run [demo.py](demo.py) from the repository root with Python 3.8+. On Windows you can replace `python` with `py -3`. Everything runs offline with the standard library.

```sh
python demo.py --naive
```

```text
naive | starting stock 10 | each event removes 3
PASS  single      A      expected 7  actual 7
FAIL  retry       A A    expected 7  actual 4
PASS  distinct    A B    expected 4  actual 4
FAIL  late retry  A B A  expected 4  actual 1
```

Exit code **1** is intentional. A single delivery passes. A retry ships nothing new, yet three more units disappear.

```sh
python demo.py
```

The corrected handler leaves **7, 7, 4, 4** and exits **0**. Any mismatch returns **1**. Try removing the check for a repeated ID in `fixed`. Which rows turn red?

| What a patch might do | Evidence that rules it out |
| --- | --- |
| Count every delivery | `A A` must leave 7 |
| Ignore equal quantities | `A B` must leave 4 |
| Remember only the last ID | `A B A` must leave 4 |

The line between vibe coding and agentic engineering is the acceptance decision. The first green row can make a patch feel right. With the expected results written down, another engineer can challenge it, reproduce a failure and say exactly which promise broke.

This example covers sequential deliveries in one in-memory run. It makes no claim about concurrent workers or persistence across restarts. [Read the completed handoff and review](example.md).

## Use it on your next change

Copy [Project rules](templates.md) into your project's `AGENTS.md`. Fill in permissions and the local test command first. Paste the task contract into an issue and write the expected result. Give the agent the [assignment](templates.md#assignment-from-coordinator-to-implementer) with a link to the issue.

> Read AGENTS.md and the linked issue. Start at the revision in the assignment. Find a case where the acceptance check could pass despite a bug. Resolve any ambiguity with me, then implement the change and fill in the handoff.

1. **Agree on the outcome.** The coordinator names one implementer who stays responsible through evidence and corrections. Before coding, either can challenge the contract with a concrete failure. Resolve ambiguity with whoever owns the decision. This can take one exchange.
2. **Follow the cause.** The implementer can cross files within the agreed intent and permissions. Report the discovery and its impact. Pause only the part that crosses ownership, changes a contract or needs more privileges. Only the coordinator assigns additional agents.
3. **Spend checks where they matter.** Start with the cheapest check that separates a correct result from a plausible mistake. Reuse a pass while the relevant code, inputs and environment still match. A change of reviewer alone adds no reason to rerun it.
4. **Review independently.** Give a fresh reviewer the contract, revision and evidence without the implementation conversation. Pick a reviewer independently of the tool or provider. Ask for a counterexample to the biggest risk. Scale the depth of review with the cost of failure.
5. **Decide and learn.** Record what was accepted and who may release it. Measure elapsed time from contract agreement to acceptance, including waits and rework. When a check misses a failure, stop the affected work and fix the cause. Prefer one sharper test over another copy of a rule.

Send updates when evidence changes the plan, a boundary blocks work or a decision is ready. Include the finding, its consequence and the next action.

[Copy the templates](templates.md) into a task or project. Keep local commands, ownership and release restrictions with the project. The coordinator can clarify wording and improve tooling within current rules. Changes to authority, mandatory steps, safety or release policy need the project owner's approval.
