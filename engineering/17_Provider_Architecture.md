# Provider Architecture

## Overview
The KAIRA Provider Architecture completely abstracts all external vendor APIs. KAIRA supports multiple AI providers simultaneously, utilizing a robust Factory pattern and runtime Registry.

## Components

### Provider Interfaces
Found in `backend/app/providers/base/`. Strictly typed ABCs guaranteeing standard behavior across models.

### Factory
The `ProviderFactory` does not hardcode vendors. Providers register themselves using `ProviderFactory.register()`.

### Registry
A dynamic runtime container maintaining all currently connected and initialized providers.

### Manager
Orchestrates lifecycles. It reads `providers.json`, instantiates enabled adapters via the Factory, and maintains failover and health loops.

### Capabilities and Metadata
Every adapter publishes `ProviderMetadata` describing exactly what it can do (`Capability`), cost (`PricingInfo`), and limits (`RateLimitInfo`).

### Selection & Failover
The Intelligence Layer dynamically interrogates the Registry to select the most suitable (or cheapest/fastest) model, triggering Fallback priorities if health checks fail.
