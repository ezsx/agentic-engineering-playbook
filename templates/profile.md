**English** · [Русский](profile.ru.md)

# Project profile

Keep one active copy at the project root. Replace the brackets. Mark unused routes unavailable. See [tool selection](../rules/tools.md).

## Scope

- Product and working root — [purpose and relative paths]
- Owner / coordinator / board — [roles and location]
- Branch, checkout and integration policy — [how work is isolated and merged]
- Read areas / write owners / protected areas — [components and paths]
- Contracts, generated files and documentation — [sources and rebuild steps]
- Implementer and independent reviewer — [model constraints if applicable]

## Tool map

| Route | Local command or MCP server and operation | Allowed scope and data | Required? | On failure, fallback allowed or forbidden? |
| --- | --- | --- | --- | --- |
| Index status | [read operation] | [expected root, coverage, readiness and revision fields] | [yes/no] | [decision and route] |
| Semantic lookup | [query operation] | [project filter and safe inputs] | [yes/no] | [decision and route] |
| Symbol references | [operation] | [components] | [yes/no] | [decision and route] |
| Exact local search | [command] | [paths and exclusions] | [yes/no] | [decision and route] |

## Checks and authority

- Setup and smallest check by change type — [command, conditions, expected result]
- Required checks and evidence location — [when, commands and output]
- External actions and sensitive resources — [who may authorize which scope]
- Merge and release — [authority, targets, proof, stop and recovery conditions]
