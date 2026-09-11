# Security Policy

OrdCloud performs real local filesystem operations. Security and data-integrity bugs are therefore treated as high priority.

## Reporting a vulnerability

Please report security-sensitive issues privately through GitHub instead of publishing exploit details in a public issue. Include:

- affected version/commit;
- operating system and Python version;
- reproduction steps;
- expected and actual behavior;
- security or data-integrity impact;
- a minimal proof of concept when safe.

Do not include personal files, credentials, tokens or other secrets.

## Security boundaries

The application is intentionally local-first and does not currently synchronize files with a remote service. Storage mutations must remain confined to the managed storage sandbox. Path traversal, symlink escapes, unsafe overwrite behavior, partial-copy corruption and destructive operations outside the managed root are security-critical concerns.

Contributors should preserve validation, atomic-copy behavior and safe deletion semantics when modifying storage code.
