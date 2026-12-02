# WordPress

This file covers WordPress-specific code, permissions, data and upgrade practices. Adapt it to the plugins and platform versions your project uses.

- Put business logic in suitable plugins or the existing component responsible for it.
- Use established WordPress APIs. Check user capabilities separately from nonces; a nonce is not permission.
- Validate and clean input, encode output for where it is used, and use prepared database queries.
- Review permissions on REST endpoints, AJAX handlers and scheduled jobs. Check multisite behavior if supported and what data becomes public.
- Version data-structure upgrades and test the PHP, WordPress and database combinations actually deployed.
- Do not modify WordPress core or treat direct production edits as the authoritative source.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
