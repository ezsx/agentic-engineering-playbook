**English** · [Русский](README.ru.md)

# Agentic Engineering Playbook

One developer can lead several agents. The lead developer sets the goal and limits, and appoints one [coordinator](rules/coordination.md) to delegate work and accept results. Each implementer owns one outcome through corrections.

```mermaid
---
config:
  flowchart:
    rankSpacing: 20
    nodeSpacing: 20
    padding: 8
---
flowchart TD
    L["Lead developer"] --> H["Coordinator"]
    H -. "Design risk" .-> A["Architect"]
    A --> S["Short contract or specification"]
    H --> S
    S --> T["Separate assignments"]
    T --> X["Implementer A · outcome A"]
    T --> Y["Implementer B · outcome B"]
    X --> E["Checks and evidence · SHA"]
    Y --> E
    E --> R["Independent review"]
    R -->|Technically ready| C["Coordinator assesses outcome at exact SHA"]
    R -->|Round 2 · blocker| Z["Coordinator blocks acceptance"]
    R -->|Round 1 · return| F["Same author corrects"]
    F --> E
    C -->|Goal missed or unproven| O["Original task stays open"]
    C -->|Accepted scope| I["Integration"]
    I -->|Evidence supports release scope| D["Release"]
    I -->|Goal missed or unproven| O
    I -.-> B["Background checks"]
    D -.-> B
    B -. "Failure" .-> H
    classDef decision fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef work fill:#dcfce7,stroke:#15803d,color:#14532d
    class L,H,C decision
    class X,Y,E work
```

Start at [AGENTS.md](AGENTS.md). Each result gets its own [review and decision](templates/review.md). Integration and release need separate proof.

## What should the system do?

An approved [specification](templates/spec.md) is the contract for the intended change. Agree on it first when a mistaken boundary would be costly. For a small fix, put the criteria and a failure case directly in the [assignment](templates/assignment.md).

The team's source of truth for how the system should work today is the current architecture documentation. Decision records explain why. [Update the affected docs](rules/delivery.md#architecture-documentation) with each material change so a new developer and their agent can trace and verify the behavior without asking the author.

## Share rules across projects

Maintain common rules here. Each project chooses when to adopt a reviewed commit. Keep its profile, architecture, permissions, commands, models and tools **outside `.engineering/`**. Use Git with [subtree](https://github.com/git/git/blob/master/contrib/subtree/git-subtree.adoc). Start at the project root on a clean, separate branch with a commit. For an empty directory only, run `git init` and `git commit --allow-empty -m "Initialize project"` first.

1. Stop if `.engineering` exists. Review the selected upstream tree, including instructions, skills and scripts, before loading it. Replace `REVIEWED_SHA` with its full commit hash.

```sh
git subtree add --prefix=.engineering --squash https://github.com/ezsx/agentic-engineering-playbook.git REVIEWED_SHA
git diff --exit-code HEAD:.engineering REVIEWED_SHA --
```

2. Use the [profile fields](templates/profile.md) to fill in the project's root `PROJECT.md`. Preserve existing settings. If that path serves another purpose, choose a free name and adjust the pointer below. Record the full upstream SHA there.
3. Append these lines to the root `AGENTS.md`, creating it if needed. Resolve conflicts with the lead developer.

```text
Read ./PROJECT.md as the only active profile. Then open ./.engineering/AGENTS.md.
Run commands from the project root. Resolve links from the file containing them.
```

4. For Russian point to `./.engineering/AGENTS.ru.md`. If a client uses `CLAUDE.md` imports, include `@AGENTS.md` once at the root. Open linked skills explicitly when needed. In a fresh session check that the agent finds the local write limits, check command and review route. Commit the local files. Keep `--squash` in the subtree commands. Integrate the install and update branches by fast-forward or a history-preserving merge. Squashing or rebasing the branch can lose subtree history and break the next update. For a squash-only project choose an independent copy.

## Update or roll back

On a clean branch check the recorded `CURRENT_SHA` against the imported tree. Stop on any difference, local edits, unexpected files or missing history. If a fresh clone lacks the recorded object, first run `git fetch --no-tags https://github.com/ezsx/agentic-engineering-playbook.git CURRENT_SHA`. Review the proposed `NEXT_SHA` before importing it. Use full hashes.

```sh
git status --short --ignored -- .engineering
git diff --exit-code HEAD:.engineering CURRENT_SHA --
git fetch --no-tags https://github.com/ezsx/agentic-engineering-playbook.git NEXT_SHA
git diff CURRENT_SHA NEXT_SHA --
```

Check changed instructions against local authority. After approval run the following commands.

```sh
git subtree pull --prefix=.engineering --squash https://github.com/ezsx/agentic-engineering-playbook.git NEXT_SHA
git diff --exit-code HEAD:.engineering NEXT_SHA --
```

Require an exact match, unchanged local settings and a passing run of the affected task in a fresh session. Record the new SHA and result in the profile before integrating. On conflict or failure leave the branch unmerged. To roll back an integrated update, use the profile’s **previous verified SHA** as `NEXT_SHA`. Keep the installed version as `CURRENT_SHA`. Repeat the review, pull and checks. Record the restored SHA and result in the profile.

## Start an independent copy

Use [GitHub's template workflow](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template). Verify the generated files against the chosen revision. In the new copy replace [the kit profile](PROJECT.md) with your own using the [profile fields](templates/profile.md). Keep `PROJECT.md` as the only active profile. Update `PROJECT.ru.md` or point it to the active file. The router and skills are at the root. Check them as above. This copy has its own history and takes updates manually.

## Improve the playbook

[Investigate a failure or test a new idea](rules/maintenance.md) and check what is safe to share. Maintainers run `python checks/check.py` at the kit root (Python 3.10+, standard library). In a customized template project, check the shared source separately. Using the instructions requires neither Python nor a tool server.
