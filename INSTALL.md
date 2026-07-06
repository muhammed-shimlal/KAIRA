# Installation

## Environment Configuration
Copy `.env.example` to `.env`:
`cp .env.example .env`

KAIRA supports unlimited API keys for all providers. Populate the keys using numbered formats (e.g., `GEMINI_API_KEY_1`, `GEMINI_API_KEY_2`). KAIRA will dynamically discover, load-balance, and rotate them. If you only have one key, `GEMINI_API_KEY` works seamlessly.

## Running
`make run-backend`
