**English** · [Русский](example.ru.md)  |  [Home](README.md) · [Templates](templates.md)

# One shipment, two deliveries

This worked example uses the actual output of [demo.py](demo.py). The roles below illustrate how a team could decide whether to accept the change.

## Contract

**Outcome.** A retry must leave the stock count unchanged. Two different shipments of the same size must both count.

**Ownership.** The inventory owner defines shipment identity. The coordinator accepts the local exercise. One implementer owns the handler, checks and corrections. They may read this repository and edit `demo.py` and both README walkthroughs. External systems are out of scope.

**Challenge before coding.** “Ignore duplicates” leaves a question open. If two orders each ship three units, are they duplicates? The owner defines one event ID per shipment. Retries keep the ID and quantity. Different IDs represent different shipments.

**Acceptance.** Each case starts with ten units of one item. Events A and B each remove three units. One event leaves seven, a retry still leaves seven, two distinct events leave four. A later retry of A must keep the count at four.

## Assignment from coordinator to implementer

> Verify that retries preserve stock under the [contract](#contract). Start at commit `8457693ff5d74ceec3aa00d99235c90aacb180cb`, which includes both versions. From the root, run `python demo.py --naive` with Python 3.8+. Trace `CASES` through `naive` and `fixed` in [demo.py](demo.py).
>
> You own verification and any corrections within the contract's file limits. Stay offline. If event identity is unclear, pause that decision and ask the inventory owner through me.
>
> Confirm the corrected counts of 7, 7, 4 and 4 in case order. Send me the revision, commands, results for both handlers, exit codes and remaining risks.

## Handoff to review

The [script](demo.py) contains both handlers. The original subtracts on every delivery. The correction remembers event IDs for the duration of a case. Each case starts fresh.

From the repository root, verify the script's Git blob and run the handlers separately. Python 3.8+ is enough. No services are required.

```sh
git rev-parse HEAD:demo.py
python demo.py --naive
python demo.py
```

Reviewed script blob → `3b3b7cb38fd12f8fcfd75de93435b370251c41e7`. Check that your working file matches it with `git hash-object demo.py` before reusing these results.

| Deliveries | Expected | Original | Corrected |
| --- | ---: | ---: | ---: |
| A | 7 | 7 | 7 |
| A A | 7 | 4 | 7 |
| A B | 4 | 4 | 4 |
| A B A | 4 | 1 | 4 |

The original exits **1**. The correction exits **0**. No behavior across runs was tested.

## Independent review

**Risk.** A handler that remembers only the most recent event passes the first three rows.

**Counterexample.** Insert B between the two deliveries of A. A last-ID check would deduct nine units in total and leave one. The corrected handler leaves four in the `late retry` row. That row already covers the concern for the reviewed script.

## Decision

**Accept the sequential example. Stop before deployment.** The exercise ends here. A real release would need evidence for two workers processing A concurrently and for a restart between deliveries. The current example loses its memory at the end of each run.

**Process change.** The original single-delivery check could never expose a retry. Keep the retry cases in the same check. Running the original handler shows the check still detects the defect.
