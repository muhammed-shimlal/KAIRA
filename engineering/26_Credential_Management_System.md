# Credential Management System

## Overview
To guarantee absolute reliability, KAIRA implements a dynamic, highly concurrent Credential Management System. AI Providers no longer pull API keys directly from the environment. Instead, they request a key from the `CredentialManager`.

## Unlimited Credential Support
The configuration natively supports **Unlimited Credentials**. 
Instead of a single `GROQ_API_KEY`, KAIRA expects numbered formats:
- `GROQ_API_KEY_1`
- `GROQ_API_KEY_2`
- `GROQ_API_KEY_N`

The `CredentialLoader` automatically discovers all of these using RegEx pattern matching via the `AppSettings.get_credentials_for_prefix()` helper.

## Backward Compatibility
KAIRA remains fully backwards compatible. If you only provide the legacy `GROQ_API_KEY`, the system will capture it, automatically convert it into a `CredentialPool` containing exactly 1 credential, and apply the exact same rotation and failover logic.

## Validation
On startup, the loader:
- Checks that all parsed keys are non-empty.
- Deduplicates keys. If `GROQ_API_KEY_1` matches `GROQ_API_KEY_2`, the duplicate is dropped.
- Warns if no credentials are found for known providers.
- Masks API keys strictly in logs (`sk-a...b123`) to prevent secret leakage.

## Automatic Rotation & Load Balancing
The `CredentialManager` distributes requests across all discovered keys inside a pool. The `ADAPTIVE` strategy ensures that keys with high latency or high token usage are deprioritized relative to fresh, fast keys.

## Rate Limit Recovery & Automatic Cooldown
If a provider returns `429 Too Many Requests`:
1. The AI Provider notifies the `CredentialManager`.
2. The credential enters `CredentialStatus.RATE_LIMITED`.
3. A penalty cooldown is applied (`60s * failure_count`).
4. The adapter requests another healthy key from the pool and retries the HTTP request transparently.

## Provider Failover
If the `CredentialManager` raises a `PoolExhaustedException` (e.g. all 20 Gemini keys are rate-limited or banned), the `ProviderManager` initiates a **Provider Failover**, automatically switching the conversation to the next available provider (like DeepSeek) without dropping the user's request.
