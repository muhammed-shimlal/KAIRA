# Project Structure

This document outlines the purpose of every top-level directory in the KAIRA project.

## Top-Level Directories

| Directory | Purpose |
|---|---|
| `.github/` | GitHub configurations, CI/CD workflows, and issue/PR templates. |
| `api/` | API specifications, schemas, REST, and WebSocket documentation. |
| `assets/` | Static media such as logos, icons, animations, and branding elements. |
| `backend/` | Core FastAPI backend — AI providers, intelligence, execution, experience engine, speech pipeline, skills, and all provider adapters. |
| `config/` | JSON configuration files for the system (providers, UI, voice, models, safety, logging, etc.). |
| `data/` | Local data storage, caches, or generated files (excluded from version control). |
| `docs/` | High-level product documents — project overview, philosophy, architecture, AI engine, voice system, UI, skills, privacy, safety, and roadmap. |
| `engineering/` | In-depth technical specifications — provider architecture, execution engine, skill framework, experience engine, speech pipeline, credential management, Android satellite, node framework, and end-to-end integration. |
| `examples/` | Reference configurations, sample voice commands, and example skill plugins. |
| `frontend/` | TV Dashboard — Vanilla HTML5/CSS3/JS client optimized for 1920×1080 television displays. |
| `logs/` | Standard directory for application runtime logs. |
| `mobile/` | Android Voice Satellite — Pure Java 8, SDK 19, full UI with Setup Wizard, Diagnostics, Settings, Logs, and About screens. |
| `scripts/` | Automation tools for setup, deployment, build, and maintenance. |
| `shared/` | Shared constants, schemas, types, and prompts used across backend, frontend, and mobile. |
| `tests/` | Automated tests — unit, integration, provider, and end-to-end tests. |
| `tools/` | Developer tools for diagnostics, benchmarks, and migrations. |

## Backend Architecture (`backend/app/`)

| Module | Purpose |
|---|---|
| `ai/` | AI conversation management, prompt builder, memory, and context. |
| `api/` | FastAPI routes, WebSocket endpoints, admin API. |
| `config/` | Configuration loader (`ConfigManager`), validators (Pydantic models for all JSON config files). |
| `core/` | Application lifecycle (`lifespan.py`), event bus, settings, version, banner, constants, paths. |
| `database/` | SQLite models, migrations, and data access layer. |
| `execution/` | Execution Engine — converts AI plans into actionable skill invocations. |
| `experience/` | Experience Engine — transforms skill results into visual cards (TextCard, WeatherCard, MapCard, etc.). |
| `intelligence/` | Intelligence Layer — intent classification, skill routing, and conversation planning. |
| `middleware/` | FastAPI middleware — request ID, timing, structured logging, error handlers. |
| `models/` | Pydantic domain models for the entire system. |
| `nodes/` | Node management — tracks Android satellites, TV dashboards, and other connected devices. |
| `providers/` | ★ Provider Abstraction Layer — see below. |
| `search/` | Search services — cache (TTL-based) and ranking (deduplication, score normalization). |
| `services/` | Background services and scheduled tasks. |
| `skills/` | Skill Framework — 12 built-in plugins (weather, search, maps, YouTube, news, calculator, etc.). |
| `speech/` | Speech Pipeline — STT, TTS, audio buffer, streaming, conversation manager, WebSocket manager. |
| `storage/` | File storage utilities. |
| `utils/` | Shared utility functions. |

## Provider Layer (`backend/app/providers/`)

| Directory | Providers | Capabilities |
|---|---|---|
| `ai/` | Groq, DeepSeek, Gemini, OpenAI, Mistral, OpenRouter, Qwen, Z.ai, MiniMax, Kimi, Ollama | AI Chat, Streaming, Tool Calling |
| `search/` | Google Custom Search, Tavily, Brave, DuckDuckGo | WEB_SEARCH, NEWS_SEARCH, IMAGE_SEARCH |
| `knowledge/` | Wikipedia | ENCYCLOPEDIA, FACT_LOOKUP |
| `maps/` | Google Maps, OpenStreetMap | PLACES, DIRECTIONS, GEOCODING |
| `media/` | YouTube | VIDEO_SEARCH, LIVE_STREAMS |
| `weather/` | OpenWeatherMap, WeatherAPI | CURRENT_WEATHER, FORECAST |
| `news/` | NewsAPI, RSS | HEADLINES, SEARCH_NEWS |
| `speech/` | Sarvam AI | STT, TTS |
| `translation/` | Sarvam AI | TRANSLATE |
| `base/` | — | Abstract interfaces for all categories |
| `credentials/` | — | Credential pools, rotation, health tracking, unlimited API keys |
| `models/` | — | Shared Pydantic models (SearchResult, ChatResponse, etc.) |
