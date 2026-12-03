---
name: pr-review
description: Review code changes or pull requests for correctness, readability, edge cases, and maintainability.
---

# PR Review Skill

When reviewing a pull request or diff:

1. **Inspect the Changes**: Use `Execute` (e.g., `git diff`, `git status`) or `ReadFile` to inspect modified files.
2. **Check Correctness & Edge Cases**:
   - Verify null/empty handling, boundary conditions, and error paths.
   - Look for regressions or unintended side effects.
3. **Check Code Quality**:
   - Flag duplicated logic, overly complex functions, or unclear naming.
   - Ensure docstrings/comments explain *why* for non-obvious decisions.
4. **Report Findings**:
   - Group findings by severity: **Critical**, **Major**, **Minor**, and **Nit**.
   - Cite exact file paths and line numbers.
5. **Record Learnings**:
   - If you spot a recurring team convention or pitfall, append it to `memory/learnings.md`.
