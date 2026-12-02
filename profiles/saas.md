# Hosted services and SaaS

This file covers customer separation, subscriptions and reliability for hosted software services. Adapt it to your product's account and billing model.

A tenant is a customer organization whose data must stay separate from others.

- Define which tenant or user owns each resource.
- Keep tenants separate in storage, queries, caches, exports, search and background jobs.
- For subscriptions, define who decides access rights, who pays, who owns resources, and how subscription states change.
- Handle repeated or replayed billing notifications safely. Compare local billing state with the provider and resolve differences.
- Use test payment environments during development.
- Monitor critical user journeys and billing differences. Test downgrades and failed payments without losing customer data.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
