# WordPress

Keep business logic in appropriately scoped plugins or existing authoritative components. Use established WordPress APIs; check capabilities independently of nonces. Validate and sanitize inputs, escape at the output boundary, and use prepared queries. Review REST permissions, AJAX handlers, scheduled jobs, multisite behavior if supported, and public/private projections. Version schema upgrades and verify on the actual deployed PHP/WordPress/database combinations. Avoid modifying core or relying on production edits as source of truth.

Apply relevant [canonical standards](../standards/README.md) and document project-specific tool versions, commands and gates in the [project contract](../templates/PROJECT.md).
