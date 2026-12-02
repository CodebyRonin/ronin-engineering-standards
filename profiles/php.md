# PHP

Use this guidance for projects built with PHP.

- Record the PHP versions and extensions the project actually supports.
- Use Composer lockfiles for applications, suitable static analysis, tests and dependency vulnerability checks. Static analysis checks code without running it.
- Distinguish runtime dependencies from development-only dependencies.
- Use typed interfaces and strict types where they fit project conventions.
- Test deployed runtimes instead of adding speculative version combinations.
- Record both web and command-line PHP versions if they differ.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
