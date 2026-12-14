**English** · [Русский](tools.ru.md)

# Search and tools

Look up approved tools in the project's active profile (see [profile format](../templates/profile.md)). Check the actual client inventory. A registered MCP server can expose read and write operations. Use only the named operations with the allowed data. If the profile specifies local search, use it directly. If a required tool is missing, unconfigured or unavailable, use only an explicitly allowed fallback. Otherwise stop that step and notify the coordinator.

| Need | First action | Evidence |
| --- | --- | --- |
| Identify a checkout | Run `git rev-parse --show-toplevel`, `git rev-parse HEAD`, `git status --short --branch` | Root, exact SHA, branch and local differences |
| Find an unfamiliar path | Follow the profile's search route or list allowed paths locally | Candidate files and symbols |
| Trace a known name | Use symbol references, then exact text search | Definition, callers, tests and docs |
| Verify a claim | Inspect the local target revision and follow the actual entry point | Relevant source and observed behavior if executed |

## If the project uses an index

1. Use the profile's read-only status operation. Match the repository and root, scope and branch to the intended checkout. Check readiness and the indexed revision against the target SHA. Account for uncommitted changes separately.
2. Do not query on a root or SHA mismatch, missing status or insufficient coverage. Apply the same fallback rule. Report the mismatch and what would unblock the step.
3. On a healthy index, search by intent. Check hits in the working version. On a miss, use exact symbols and the permitted local route, such as `git grep -n -F -- "symbol"` for tracked files. Check new files separately if relevant. A search miss cannot establish absence.
4. Report gaps that affect the outcome to the coordinator. Submitting feedback to a service is a write. In read-only mode keep the finding in the handoff. Never start an index build, change an integration or send source to an unapproved service as a side effect of search.

Optional reference — [repo-semantic-mcp](https://github.com/ezsx/repo-semantic-mcp) (alpha).
