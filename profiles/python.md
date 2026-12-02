# Python

This file adds Python guidance for environments, dependencies, safe inputs and testing. Adapt it to the platforms and interpreter versions your project supports.

- Record supported interpreter versions. Use an isolated environment and dependency inputs that can be reproduced.
- Keep imports free of unintended actions; use explicit program entry points and document setup.
- Prefer the standard library when it meets the need. Use type hints at important boundaries and suitable formatting, linting and test tools.
- Validate paths, arguments passed to other programs, data loaded into objects, and network time limits.
- Package and test on the platforms the project actually supports.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
