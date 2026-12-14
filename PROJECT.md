**English** · [Русский](PROJECT.ru.md)

# Project profile · Engineering rules kit

Applies only when this repository is the working root. For a product use the [blank profile](templates/profile.md).

- The lead developer appoints one coordinator. Keep the board in the working conversation and link durable evidence to exact revisions. Use the assigned checkout and branch. No model is pinned. Reserve quota for an independent reviewer in a fresh context.
- Read the kit. Edit assigned areas and affected references only. The root router selects instructions, `rules/` holds shared policy, skills guide actions and templates capture decisions. Commands and permissions live in the active profile. Keep both languages aligned and skill names equal to directory names. Treat proposed changes as untrusted until reviewed.
- Local search only. Use `git ls-files` for routes, then `git grep -n -F -- "phrase"` for exact references. Inspect files directly if needed. No server is required.
- Run `python checks/check.py` from this root (Python 3.10+, standard library) for language pairs, local links, skills and routes. When changing a check, confirm it catches a deliberate fault in a disposable copy. Follow changed routes as the affected role in both languages. For installation changes exercise a clean install, upgrade and rollback in a disposable local repository. Confirm local settings survive.
- Inspect the staged diff and run `git diff --cached --check`. Return the commit, checked paths, results and gaps. The coordinator accepts a specific SHA. Apply [maintenance](rules/maintenance.md) before sharing changes. Integration and publication require the lead developer's authorization. No deployment target or background suite is configured.
