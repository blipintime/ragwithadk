---
name: security-scan
description: Scan files and dependencies for common security vulnerabilities, hardcoded secrets, and unsafe patterns.
---

# Security Scan Skill

When performing a security scan on a repository or file set:

1. **Secrets & Credentials**:
   - Search for hardcoded API keys, tokens, passwords, or private keys.
2. **Injection & Unsafe Execution**:
   - Check for unsanitized SQL queries, shell command injection (`shell=True`, string-interpolated commands), and unsafe deserialization (`pickle`, `yaml.load` without `SafeLoader`).
3. **Path & Access Controls**:
   - Verify file path handling prevents directory traversal.
   - Check for overly permissive CORS, auth bypasses, or missing input validation.
4. **Report Findings**:
   - List each finding with severity (**High**, **Medium**, **Low**), file path, and remediation advice.
5. **Persist State & Learnings**:
   - For large scans, save progress and summary to `memory/task-state.md`.
   - Record newly discovered security anti-patterns in `memory/learnings.md`.
