# Security policy

## Reporting a vulnerability

Do not open a public issue for a security vulnerability or exposed credential. Instead, contact the repository owner privately through GitHub and include:

- the affected file, endpoint, or workflow;
- steps to reproduce the issue;
- potential impact;
- whether any credential or personal data may have been exposed.

## Secrets and credentials

CrisisVision requires an NVIDIA NIM API key for live model calls. Store it only in local environment files or a secret manager. Never commit `.env` files, API keys, tokens, or service credentials.

If a credential is accidentally committed:

1. Rotate or revoke it immediately.
2. Remove it from the current tree in a normal commit.
3. Treat the old value as compromised even after removal; ordinary commits do not erase git history.

## Safety-critical scope

CrisisVision is a prototype and does not provide real emergency services. Reports involving unsafe, misleading, or potentially harmful emergency guidance are in scope for correction even when they are not traditional security vulnerabilities.
