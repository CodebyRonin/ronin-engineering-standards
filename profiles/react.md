# React and frontend UI

This file covers clear, accessible React interfaces and manageable component state. Use it when designing or reviewing frontend changes.

- Give each component a clear job. Avoid storing duplicate state that can be derived from other state.
- Separate data fetching from display where useful.
- Provide clear loading, error, empty-result and permission states.
- Use controls with the correct meaning, keyboard support, visible focus and layouts that fit supported screens.
- Never rely on browser state or hidden buttons to enforce permissions.
- Measure the need before adding global state or performance abstractions.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
