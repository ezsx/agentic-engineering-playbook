**English** · [Русский](tools.ru.md)

# Search and tools

Use the active [profile format](../templates/profile.md) to locate the project's approved tools. Check the actual client inventory. A registered MCP server can expose read and write operations. Use only the named operations with the allowed data. If no service is configured, start locally.

| Need | First action | Evidence |
| --- | --- | --- |
| Identify a checkout | Run `git rev-parse --show-toplevel`, `git rev-parse HEAD`, `git status --short --branch` | Root, exact SHA, branch and local differences |
| Find an unfamiliar path | Ask the configured semantic search about behavior and components | Candidate files and symbols |
| Trace a known name | Use symbol references, then exact text search | Definition, callers, tests and docs |
| Verify a claim | Inspect the local target revision and follow the actual entry point | Relevant source and observed behavior if executed |

## Before using an index

1. Use the profile's read-only status operation. Match the repository and root, scope and branch to the intended checkout. Check readiness and the indexed revision against the target SHA. Account for uncommitted changes separately.
2. If the root is wrong, do not query. Treat missing status, incomplete coverage, an old revision or unavailable service as insufficient evidence. Use the profile's fallback decision. For a required tool, absence of permission to fall back blocks only that dependent step. Report the reason and what would unblock it.
3. On a healthy index, search by intent. Check hits in the working version. On a miss, use exact symbols and the permitted local route, such as `git grep -n -F -- "symbol"` for tracked files. Check new files separately if relevant. A search miss cannot establish absence.
4. Report gaps that affect the outcome. Never start an index build, change an integration or send source to an unapproved service as a side effect of search.
