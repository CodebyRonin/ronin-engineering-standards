# AWS infrastructure

Use this guidance when a project runs on Amazon Web Services (AWS).

- Give roles only the permissions they need. Prefer short-lived credentials where suitable.
- Separate environments and accounts where appropriate. Keep secrets out of code and logs; use managed secret storage when justified.
- Record which identities services run as, service limits, encryption and key access, and recovery arrangements.
- Keep infrastructure configuration in version control where practical.
- Review spending, alerts and deployment permissions before enabling services.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
