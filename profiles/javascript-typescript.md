# JavaScript and TypeScript

Use this guidance for projects built with JavaScript or TypeScript.

- Record runtime and package-manager versions. Commit application lockfiles where appropriate so dependencies can be reproduced.
- Use TypeScript or deliberate runtime checks at important boundaries. Type declarations alone do not validate incoming JSON.
- Keep server secrets out of browser code. Check permissions on the server.
- Avoid rendering untrusted content unsafely and check dependencies for vulnerabilities.
- Verify builds and important user journeys on supported browsers and runtimes.

Apply the relevant adopted [standards](../standards/README.md). Record project-specific versions, commands and required checks in the existing [project agreement](../templates/PROJECT.md).
