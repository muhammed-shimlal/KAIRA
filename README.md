# 🏠 KAIRA — AI Home Operating System

> **One Home. One Assistant. Endless Possibilities.**

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-3776AB.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com)
[![Android SDK 19+](https://img.shields.io/badge/Android-SDK%2019+-3DDC84.svg)](https://developer.android.com)

KAIRA is a modular, AI-powered Home Operating System that transforms everyday household electronics — an old Android phone, a laptop, and a television — into an intelligent, multilingual, family-friendly assistant. Built with a strict **"Reuse Before Replace"** philosophy and **privacy-first** design, KAIRA brings accessible AI to the living room without requiring expensive smart home ecosystems.

**Current Version: `2.1.0`**

---

## ✨ Core Philosophy

| Principle | Description |
|---|---|
| 🛡️ **Family & Safety First** | An always-on Family Safe Mode ensures every response is appropriate for children, parents, and grandparents sharing the same living room. |
| 🗣️ **Malayalam-First Interaction** | Natively designed for Kerala households. KAIRA understands pure Malayalam, English, and naturally mixed-language conversations. |
| 📺 **Visual Learning** | Why just listen when you can see? The **Experience Engine** pairs voice responses with educational images, maps, charts, and videos directly on the TV. |
| 🔒 **Privacy by Design** | Voice-first interaction with **no cameras**. All personal data stays local in SQLite. No cloud accounts required for core operation. |
| ♻️ **Reuse Before Replace** | Built to run on repurposed hardware. An old ₹2000 Android phone becomes a professional-grade microphone node. |

---

## 🏗️ Hardware Architecture

KAIRA proves modern AI doesn't require specialized hardware. It assigns specific roles to repurposed electronics:

```
┌─────────────────────────────────────────────────────────────────┐
│                     KAIRA HARDWARE LAYOUT                       │
│                                                                 │
│   📱 THE EARS                    💻 THE BRAIN                   │
│   Samsung Galaxy J110G           Laptop / Mini PC / RPi         │
│   Android 4.4.4 (SDK 19)        Python 3.12 + FastAPI           │
│   Always-on Microphone           Provider Layer                 │
│   PCM16 Audio Capture            Intelligence Engine            │
│   WebSocket Transport            Skill Framework                │
│          │                       Credential Manager             │
│          │         WebSocket              │                     │
│          └──────────────────────►│         │                     │
│                                  │         │   WebSocket         │
│                                  │         ├──────────────►│     │
│                                                            │     │
│                                            📺 THE FACE     │     │
│                                            Television            │
│                                            Dashboard UI          │
│                                            Visual Cards           │
│                                            Audio Playback         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🧠 How KAIRA Thinks

KAIRA doesn't blindly forward every query to an LLM. It uses an intelligent multi-stage pipeline:

```
User speaks Malayalam
        │
        ▼
  ┌─────────────┐     ┌──────────────┐     ┌────────────────┐
  │  Sarvam STT │────►│  Language     │────►│  Translation   │
  │  (saaras:v1)│     │  Detection   │     │  ML → EN       │
  └─────────────┘     └──────────────┘     └────────┬───────┘
                                                     │
                                                     ▼
                                           ┌─────────────────┐
                                           │  Intent Planner  │
                                           │  (Intelligence)  │
                                           └────────┬────────┘
                                                     │
                         ┌───────────────────────────┼────────────────────┐
                         ▼                           ▼                    ▼
                  ┌─────────────┐          ┌──────────────┐     ┌──────────────┐
                  │ WeatherSkill│          │ SearchSkill  │     │ ConvoSkill   │
                  │ (API call)  │          │ (Web Search) │     │ (AI Chat)    │
                  └──────┬──────┘          └──────┬───────┘     └──────┬───────┘
                         │                        │                    │
                         └────────────────────────┼────────────────────┘
                                                  ▼
                                        ┌─────────────────┐
                                        │ Experience       │
                                        │ Engine           │
                                        │ (Card Builder)   │
                                        └────────┬────────┘
                                                  │
                              ┌───────────────────┼───────────────┐
                              ▼                   ▼               ▼
                       ┌────────────┐     ┌────────────┐   ┌────────────┐
                       │ Translation│     │ TTS        │   │ Dashboard  │
                       │ EN → ML    │     │ (bulbul:v1)│   │ WeatherCard│
                       └────────────┘     └────────────┘   └────────────┘
                                                  │               │
                                                  ▼               ▼
                                          ┌──────────────────────────┐
                                          │   📺 TV: Audio + Visual  │
                                          └──────────────────────────┘
```

---

## 🔌 Provider Abstraction Layer

KAIRA's most powerful architectural feature. The Intelligence Layer **never** knows which provider executes a request. It simply asks for a **capability**, and the system routes it automatically.

### AI Providers (10+)

| Provider | Status | Streaming | Tool Calling |
|---|---|---|---|
| Groq | ✅ Primary | ✅ | ✅ |
| DeepSeek | ✅ Secondary | ✅ | ✅ |
| Gemini | ✅ Fallback | ✅ | ✅ |
| OpenAI | ✅ Available | ✅ | ✅ |
| Mistral | ✅ Available | ✅ | ✅ |
| OpenRouter | ✅ Available | ✅ | ✅ |
| Qwen | ✅ Available | ✅ | ✅ |
| Z.ai (GLM) | ✅ Available | ✅ | ✅ |
| MiniMax | ✅ Available | ✅ | — |
| Kimi | ✅ Available | ✅ | — |
| Ollama (Local) | ⚙️ Optional | ✅ | — |

### Search, Knowledge, Maps & Media

| Category | Provider | Capability |
|---|---|---|
| **Search** | Google Custom Search | `WEB_SEARCH`, `IMAGE_SEARCH`, `NEWS_SEARCH` |
| **Search** | Tavily | `WEB_SEARCH`, `NEWS_SEARCH`, `FACT_LOOKUP` |
| **Search** | Brave Search | `WEB_SEARCH` |
| **Search** | DuckDuckGo | `WEB_SEARCH` |
| **Knowledge** | Wikipedia | `ENCYCLOPEDIA`, `FACT_LOOKUP` |
| **Maps** | Google Maps | `PLACES`, `DIRECTIONS`, `GEOCODING` |
| **Maps** | OpenStreetMap | `GEOCODING` |
| **Media** | YouTube | `VIDEO_SEARCH`, `LIVE_STREAMS` |
| **Weather** | OpenWeatherMap | `CURRENT_WEATHER`, `FORECAST` |
| **Weather** | WeatherAPI | `CURRENT_WEATHER` |
| **News** | NewsAPI | `HEADLINES`, `SEARCH_NEWS` |

### Speech & Translation

| Provider | Capability | Models |
|---|---|---|
| Sarvam AI | STT | `saaras:v1` |
| Sarvam AI | TTS | `bulbul:v1` |
| Sarvam AI | Translation | `mayura:v1` |

### Capability-Based Routing

```python
# The Intelligence Layer simply requests a capability:
provider = provider_manager.get_provider_by_capability("VIDEO_SEARCH")
# → Automatically returns YouTubeAdapter (highest priority)

provider = provider_manager.get_provider_by_capability("ENCYCLOPEDIA")
# → Automatically returns WikipediaAdapter
```

### Unlimited Credential Pools & Auto-Failover

```env
# Add unlimited API keys per provider
GROQ_API_KEY_1=gsk_xxxx
GROQ_API_KEY_2=gsk_yyyy
GROQ_API_KEY_3=gsk_zzzz
# ... up to GROQ_API_KEY_999
```

If any key hits a **429 Rate Limit**, **401 Auth Error**, **5xx Server Error**, or **Timeout**:
1. The key is marked unhealthy and enters cooldown.
2. The next healthy key is acquired instantly.
3. The request is retried transparently.
4. If ALL keys for a provider are exhausted, `ProviderManager` automatically fails over to the next priority provider.

**Zero interruption to the user's conversation.**

---

## 🛠️ Software Stack

| Layer | Technology | Purpose |
|---|---|---|
| **Backend** | Python 3.12, FastAPI, Uvicorn | Core system, async API handling, WebSocket server |
| **Frontend** | Vanilla HTML5, CSS3, JavaScript | TV Dashboard optimized for 1920×1080 displays |
| **Database** | SQLite | Local-first storage for settings, reminders, calendar |
| **Voice Engine** | Sarvam AI | Malayalam/English STT, TTS, and Translation |
| **Mobile** | Android SDK 19, Java 8 | Voice satellite for old Android phones |
| **Config** | Pydantic, JSON, `.env` | Type-safe configuration with validation |
| **Logging** | structlog | Structured JSON logging with request tracing |
| **HTTP** | httpx (async) | All provider API calls |
| **WebSocket** | FastAPI WebSockets | Real-time dashboard & Android communication |

---

## 📁 Project Structure

```
KAIRA/
├── backend/                  # Core Python backend
│   └── app/
│       ├── ai/               # AI conversation management
│       ├── api/               # FastAPI routes & WebSocket endpoints
│       ├── config/            # Configuration loader & validators
│       ├── core/              # Application lifecycle, events, settings
│       ├── database/          # SQLite models & migrations
│       ├── execution/         # Execution Engine (plan → action)
│       ├── experience/        # Experience Engine (response → visual cards)
│       ├── intelligence/      # Intent classification & skill routing
│       ├── middleware/        # Request ID, timing, logging, error handling
│       ├── models/            # Pydantic domain models
│       ├── nodes/             # Node management (Android, TV, etc.)
│       ├── providers/         # ★ Provider Abstraction Layer
│       │   ├── ai/            #   10+ AI provider adapters
│       │   ├── base/          #   Abstract interfaces (AI, Search, Maps, Media, Knowledge)
│       │   ├── credentials/   #   Credential pools, rotation, health tracking
│       │   ├── knowledge/     #   Wikipedia adapter
│       │   ├── maps/          #   Google Maps, OpenStreetMap adapters
│       │   ├── media/         #   YouTube adapter
│       │   ├── models/        #   Shared response models (SearchResult, etc.)
│       │   ├── news/          #   NewsAPI, RSS adapters
│       │   ├── search/        #   Google, Tavily, Brave, DuckDuckGo adapters
│       │   ├── speech/        #   Sarvam STT/TTS adapters
│       │   ├── translation/   #   Sarvam translation adapter
│       │   └── weather/       #   OpenWeather, WeatherAPI adapters
│       ├── search/            # Search cache & ranking service
│       ├── services/          # Background services
│       ├── skills/            # ★ Skill Framework (12 plugins)
│       │   └── plugins/       #   Weather, Search, Maps, YouTube, News, etc.
│       ├── speech/            # Speech pipeline (STT, TTS, buffer, stream)
│       ├── storage/           # File storage utilities
│       └── utils/             # Shared utilities
│
├── config/                   # JSON configuration files
│   ├── providers.json        #   Provider registry (priorities, timeouts)
│   ├── voice.json            #   Voice settings
│   ├── ui.json               #   UI theme settings
│   └── ...                   #   8 more config files
│
├── frontend/                 # TV Dashboard
│   └── dashboard/
│       ├── index.html        #   Main dashboard page
│       ├── css/              #   Styles & animations
│       └── js/               #   WebSocket, renderer, audio player
│
├── mobile/                   # Android Voice Satellite
│   └── android/
│       └── app/src/main/
│           ├── java/         #   Pure Java 8 application
│           │   └── com/kaira/voicesatellite/
│           │       ├── activities/   # MainActivity, Setup, Settings, Diagnostics, Logs, About
│           │       ├── audio/        # PCM16 AudioRecorder
│           │       ├── config/       # NodeSettings (SharedPreferences)
│           │       ├── services/     # VoiceSatelliteService (foreground)
│           │       └── websocket/    # WebSocket transport layer
│           └── res/          #   XML layouts, colors, strings, styles
│
├── docs/                     # 17 product & architecture documents
├── engineering/              # 28 technical specification documents
├── tests/                    # Unit, integration & provider tests
├── scripts/                  # Build, setup, deploy automation
├── .env.example              # ★ Complete environment template
└── requirements.txt          # Python dependencies
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12+
- An Android phone (SDK 19+) for the voice satellite
- A TV or monitor for the dashboard

### 1. Clone & Install

```bash
git clone https://github.com/muhammed-shimlal/KAIRA.git
cd KAIRA
python -m venv backend/venv
backend\venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

### 2. Configure

```bash
copy .env.example .env
# Edit .env with your API keys
```

### 3. Run the Backend

```bash
python -m uvicorn backend.app.main:app --host 0.0.0.0 --port 8000
```

### 4. Open the Dashboard

Navigate to `http://<your-ip>:8000/dashboard` on your TV's browser.

### 5. Connect the Android Satellite

Build the Android app in `mobile/android/` using Android Studio or Gradle, install it on your phone, and configure the backend IP in the Setup Wizard.

---

## 🔧 Configuration

KAIRA uses a standardized environment variable pattern for **every** provider:

```env
########################################################
# PROVIDER_NAME
########################################################
PROVIDER_ENABLED=true
PROVIDER_BASE_URL=https://api.example.com/v1
PROVIDER_DEFAULT_MODEL=model-name
PROVIDER_TIMEOUT=60
PROVIDER_RETRY=3
PROVIDER_PRIORITY=PRIMARY
PROVIDER_API_KEY_1=sk-xxx
PROVIDER_API_KEY_2=sk-yyy
# ... unlimited keys
```

See [`.env.example`](.env.example) for the complete template covering all 20+ providers.

---

## 📊 Skills Framework

KAIRA includes 12 built-in skills that the Intelligence Layer routes to automatically:

| Skill | Trigger Examples | Provider Used |
|---|---|---|
| 🗣️ Conversation | "Tell me about black holes" | AI Provider |
| 🌤️ Weather | "What's the weather in Kochi?" | OpenWeather / WeatherAPI |
| 🔍 Search | "Search for Python tutorials" | Google / Tavily / Brave |
| 📚 Wikipedia | "Who is Albert Einstein?" | Wikipedia API |
| 🎬 YouTube | "Show me Django tutorials" | YouTube Data API |
| 🗺️ Maps | "Where is the Eiffel Tower?" | Google Maps / OSM |
| 📰 News | "Latest AI news" | NewsAPI |
| 🧮 Calculator | "What is 25 × 47?" | Local computation |
| 🕐 Clock | "What time is it?" | System clock |
| ⏰ Reminder | "Remind me to call Mom at 5pm" | Local scheduler |
| 🌐 Translation | "Translate hello to Malayalam" | Sarvam Translation |
| ⚙️ System | "System status" | Internal diagnostics |

---

## 📺 Experience Engine Cards

The Experience Engine transforms raw provider responses into rich visual cards displayed on the TV:

| Card Type | Used For |
|---|---|
| `TextCard` | AI responses, general information |
| `SourceCard` | Search results with clickable sources |
| `WeatherCard` | Temperature, humidity, forecast |
| `MapCard` | Location pins, directions |
| `VideoCard` | YouTube video embeds |
| `GalleryCard` | Image search results |
| `NewsCard` | News headlines with thumbnails |
| `ComparisonCard` | Side-by-side comparisons |

---

## 📱 Android Voice Satellite

The Android app is purpose-built as a dedicated voice capture device:

- **Target:** Android 4.4.4 KitKat (SDK 19) — runs on Samsung Galaxy J110G
- **Language:** Pure Java 8 (no Kotlin, no AndroidX, no Jetpack Compose)
- **Layouts:** XML with LinearLayout/RelativeLayout only
- **Features:**
  - First-run Setup Wizard
  - Live status dashboard (backend, WebSocket, battery, WiFi)
  - Hardware diagnostics
  - Log viewer
  - Settings management
  - Auto-start on boot with wake lock
  - Automatic WebSocket reconnection

---

## 🏥 Health Monitoring

KAIRA tracks the health of every provider and credential in real-time:

- Latency per request
- Success/failure rates
- 429 (rate limit) frequency
- Credential rotation count
- Timeout tracking
- Automatic cooldown and recovery

---

## 📚 Documentation

### Product Documentation (`/docs`)
| Document | Description |
|---|---|
| [Project Overview](docs/00_Project_Overview.md) | High-level system overview |
| [Vision & Mission](docs/01_Vision_and_Mission.md) | Why KAIRA exists |
| [Product Philosophy](docs/02_Product_Philosophy.md) | Core design principles |
| [System Architecture](docs/03_System_Architecture.md) | Full architecture diagram |
| [AI Engine](docs/04_AI_Engine.md) | How the AI layer works |
| [Voice System](docs/05_Voice_System.md) | Speech pipeline design |
| [User Interface](docs/06_User_Interface.md) | TV dashboard UX |
| [Skills](docs/07_Skills.md) | Skill framework documentation |
| [Internet Services](docs/08_Internet_Services.md) | External API integrations |
| [Content Safety](docs/09_Content_Safety.md) | Family safety filters |
| [Privacy](docs/10_Privacy.md) | Data handling & privacy policy |
| [Development Roadmap](docs/15_Development_Roadmap.md) | Future plans |

### Engineering Specifications (`/engineering`)
28 detailed technical documents covering Provider Architecture, Execution Engine, Skill Framework, Experience Engine, Speech Pipeline, Credential Management, Android Voice Satellite, Node Framework, and End-to-End Integration.

---

## 🚀 Project Status & Roadmap

| Phase | Status | Description |
|---|---|---|
| Phase 0 | ✅ Complete | System Architecture, UX & Documentation |
| Phase 1 | ✅ Complete | Core Voice Assistant & FastAPI Backend |
| Phase 2 | ✅ Complete | Internet Intelligence (Search, Maps, Media, Knowledge) |
| Phase 3 | ✅ Complete | Visual Learning & TV Dashboard |
| Phase 4 | 🔄 In Progress | Production Integration & End-to-End Testing |
| Phase 5 | 📋 Planned | Smart Home (IoT, MQTT) & Offline AI Support |

---

## 🤝 Contributing

KAIRA is an open architecture project designed to grow. Contributions are welcome in:

- 🐍 Python backend development
- 📱 Android (Java) mobile development
- 🎨 Frontend UI/UX design
- 📡 IoT and home automation
- 📝 Documentation and translation

---

## 📄 License

Copyright © 2026 **Muhammed Shimlal**.

All source code in this repository is licensed under the [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0).

---

<p align="center">
  <b>Built with ❤️ in Kerala, India</b><br>
  <i>Transforming every home into an intelligent space — one old phone at a time.</i>
</p>
