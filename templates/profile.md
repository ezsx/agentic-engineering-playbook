**English** · [Русский](profile.ru.md)

# Project profile

Keep one active copy at the project root. Replace the brackets. Mark unused routes unavailable. Adapt relative links when moving the fields. See [tool selection](../rules/tools.md).

## Scope

- Product and working root — [purpose and relative paths]
- Lead developer / coordinator / board — [roles, delegation limits and location]
- Playbook — [source, adoption method, previous and current full SHA, result and integration record]
- Branch, checkout and integration policy — [how work is isolated and merged]
- Read areas / write owners / protected areas — [components and paths]
- Contracts, generated files and documentation — [sources and rebuild steps]
- Models by role — [capability, independence, quota, approved alternatives and when to reassess]

## Architecture contract

Architecture map and decision records — [where to start, current design and reasons for decisions]. Link existing sections here to keep one authoritative description.

| Layer, paths and logic | State and owner | Readers / writers | Permitted dependencies | Automated boundary check |
| --- | --- | --- | --- | --- |
| [where each decision belongs] | [source of truth and authority] | [who reads, who changes and through which interface] | [allowed directions] | [command, legal call passes, forbidden write or import fails] |

Trace each entry point to its reads and writes. Compare the map with actual callers, dependencies and stores, including background jobs. Flag missing owners and undocumented edges. When a boundary changes, update the map, design docs, decision with reason and automated check together. Prove the guard rejects a deliberate violation in an isolated fixture.

## Tool map

Local-only option — list tracked paths with `git ls-files`, then use `git grep -n -F -- "name"` within permitted paths. Mark other routes unavailable.

| Route | Local command or MCP server and operation | Allowed scope and data | Required? | On failure, fallback allowed or forbidden? |
| --- | --- | --- | --- | --- |
| Index status | [read operation] | [expected root, coverage, readiness and revision fields] | [yes/no] | [decision and route] |
| Semantic lookup | [query operation] | [project filter and safe inputs] | [yes/no] | [decision and route] |
| Symbol references | [operation] | [components] | [yes/no] | [decision and route] |
| Exact local search | [command] | [paths and exclusions] | [yes/no] | [decision and route] |

## Checks and authority

- Setup and smallest check by change type — [command, conditions, expected result]
- Required and background checks — [when, commands, evidence location, who handles failures]
- External actions and sensitive resources — [who may authorize which scope]
- Merge and release — [authority, targets, proof, stop and recovery conditions]
