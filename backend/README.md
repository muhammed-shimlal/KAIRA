# Backend Architecture

The Python FastAPI backend is strictly modular.
- **Provider Layer**: Abstracts all AI and Speech providers.
- **Credential Management**: Implements pooling, Adaptive load-balancing, unlimited API keys via `*_API_KEY_1` numbering, automatic 429 backoff, and Provider failover.
- **Skills Framework**: Pluggable capabilities.
- **Intelligence Layer**: Classifies intents and routes execution.
