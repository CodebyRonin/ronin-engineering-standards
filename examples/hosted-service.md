# Example: hosted subscription service

This fictional public app lets people buy access and maintain profiles. Authentication, customer data and payments make it T3: failures could cause significant harm. Use the hosted-service profile and relevant technology profiles.

**Define ownership → protect access → test failures → review → release → monitor.**

- Define who owns accounts, who decides access rights and how billing states change.
- Check permission for every protected action and resource. Test that one account cannot access another's data and private fields stay private.
- Test duplicate or out-of-order billing messages, failed payments, data migrations, signup and upgrades.
- Keep development and staging separate from production credentials and real charges. Test recovery with representative data.
- Obtain independent review for consequential changes, actual automated-check and staging evidence, and owner release authorization.
- Record the deployed revision, basic post-release checks and health signals.

This is an illustration, not a verified project. Results must come from the actual implementation.
