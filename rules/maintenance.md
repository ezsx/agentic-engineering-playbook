**English** · [Русский](maintenance.ru.md)

# Improve a rule

Start with a failure or a hypothesis. For a new capability, verify the claim, supported version, permissions and limits in primary documentation and the actual client. To assess a new tool or a claim about speed or cost, consider trying both approaches on the same pair of tasks. Choose one expected to benefit and one ordinary task that should stay cheap. Hold inputs and criteria fixed. Compare correctness, time to evidence, retries and quota. Report safety or cost regressions alongside gains.

1. **For incidents only, reproduce privately.** Follow [recovery](verification.md#recovery). Keep original evidence in the affected project. Rebuild a minimal counterexample from scratch with synthetic inputs. Show the old instruction, the wrong decision it allows and the expected outcome. If the case depends on identifying details, keep it local.
2. **Choose the scope.** Project commands, permissions, architecture, tool and model choices stay in the local profile. A decision another project can reproduce belongs here. The coordinator can clarify wording or improve checks within existing authority. Get the lead developer's decision before changing rights, restrictions, mandatory steps, acceptance, safety or release policy.
3. **Change at the source.** Work in a clean playbook branch. Never transfer a consumer's branch, commits, chat, logs or files. Amend the responsible rule or check, remove duplication and align both languages. Walk the case or test the hypothesis before and after the change. Verify that a legitimate neighboring action still works. Use the [kit profile](../PROJECT.md) for kit checks only.
4. **Review independently.** Have a fresh reviewer try to break the rule and inspect the entire outgoing diff and history, including intermediate versions, paths, identities, messages, links and attachments. Inspect proposed instructions and scripts for authority changes. If disclosure is uncertain, block publication. If sensitive data escaped, notify the authorized responder privately and follow local containment policy.
5. **Adopt deliberately.** Record the accepted SHA. Only publish with explicit authority. In each project [review, apply and verify](../README.md) the selected upstream version separately. Keep the prior SHA for recovery. Feed a failed adoption back into step 1.

## One record per change

> Synthetic trigger or hypothesis and invariant · local or shared, reason and approver · before/after evidence and unaffected case · reviewer and disclosure decision · accepted SHA.

Keep adoption records in each project. Record source, previous and current upstream SHA, local integration proof, result and rollback decision. Never put project identifiers in the shared record.
