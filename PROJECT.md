**English** · [Русский](PROJECT.ru.md)

# Project profile · Engineering rules kit

Applies only when this repository is the working root. For a product use the [blank profile](templates/profile.md).

- The repository owner appoints the coordinator. Keep the current board in the working conversation. Use the assigned branch and copy. No model is pinned.
- Read the kit. Edit only assigned rules and their affected references, including the matching translation. Preserve the English and Russian pair for every document. Keep both skill names equal to their directory names.
- Local search only. Use `git ls-files` for routes, then `git grep -n -F -- "phrase"` for exact references. No MCP service is required. File inspection is allowed if search fails.
- Run `git diff --cached --check`. Follow changed links and language switches in both directions. For a routing change, start from the root as the affected role and reach the correct instruction. For installation changes, exercise a clean install and an update in a disposable local repository. Confirm local settings survive.
- Return the commit, checked paths, results and gaps. The coordinator accepts a specific SHA. The owner controls publication. No deployment target.
