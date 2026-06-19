# Security and Privacy

## Authenticated sources

- Use only sources the user is authorized to access.
- Keep cookies, JWTs, API keys, passwords, and copied requests out of chat, logs, generated study material, repositories, and final deliverables.
- Accept authentication through a temporary local file or environment variables.
- Never print authentication values. Report only whether required fields are present.
- Restrict a request template to the same HTTPS host as the configured endpoint.
- Apply modest request rates and stop on repeated authorization or rate-limit failures.
- Advise deletion of temporary request files and session invalidation after use.

## Repository publishing

Exclude:

- raw course files unless redistribution is permitted;
- lecture transcripts and recordings without permission;
- student identifiers and personal data;
- cookies, tokens, request captures, `.env` files, and platform-specific private endpoints;
- answer keys or copyrighted question banks when publication is not authorized.

Publish the reusable workflow, generic scripts, schemas, templates, tests, and documentation instead.

