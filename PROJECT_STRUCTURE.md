# Project Structure

This document outlines the purpose of every top-level directory in the KAIRA project.

- **`.github/`**: GitHub configurations, CI/CD workflows, and issue/PR templates.
- **`api/`**: API specifications, schemas, REST, and WebSocket documentation.
- **`assets/`**: Static media such as logos, icons, animations, and branding elements.
- **`backend/`**: Core FastAPI backend, AI integrations, providers, intelligence, and experience engine.
- **`config/`**: JSON configuration files for the system (UI, voice, models, providers).
- **`data/`**: Local data storage, caches, or generated files (excluded from version control).
- **`docs/`**: High-level product philosophies, ADRs, references, and core vision.
- **`engineering/`**: In-depth technical specifications, deployment, schemas, and test plans.
- **`examples/`**: Reference configurations, sample voice commands, and example skills.
- **`frontend/`**: Vanilla web client for interactions via browser.
- **`logs/`**: Standard directory for application runtime logs.
- **`mobile/`**: Source code for mobile client apps (e.g., Android).
- **`scripts/`**: Automation tools for setup, deployment, build, and maintenance.
- **`shared/`**: Shared constants, schemas, types, and prompts used across backend, frontend, and mobile.
- **`tests/`**: Automated tests (unit, e2e, load, performance, etc.).
- **`tools/`**: Developer tools for diagnostics, benchmarks, and migrations.
