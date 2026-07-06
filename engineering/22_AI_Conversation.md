# AI Conversation Implementation

## Overview
KAIRA is now capable of real thought. By implementing adapters for Groq, OpenRouter, DeepSeek, Qwen, and Z.ai, we have fully actualized the abstract `AIProvider` interfaces.

## Provider Selection & Failover
Because every provider implements the exact same Python contract (`AIProvider`) and normalizes responses into `ChatResponse` and `UsageInfo`, KAIRA can switch between them at runtime. If Groq encounters a rate limit, the `ProviderManager` can seamlessly catch the `ProviderUnavailableError` and re-route the exact same `ChatRequest` to OpenRouter without the Intelligence Layer or Skills ever knowing.

## Streaming
Every provider supports `stream_chat`, which yields text deltas asynchronously. This prevents the system from hanging during long generations. The Experience Engine can technically buffer these tokens and send them to the frontend incrementally.

## The Complete Flow
1. **Speech Pipeline**: Hears "Hello" and transcribes it.
2. **Intelligence Layer**: Classifies the intent as `General Conversation` and routes the plan to `ConversationSkill`.
3. **Execution Engine**: Invokes the `ConversationSkill` via the Skill Framework.
4. **Skill Layer**: The skill constructs a strict `ChatRequest` (embedding conversation memory if needed) and asks the `ProviderManager` for an AI provider (e.g., Groq).
5. **Provider Layer**: The `GroqAdapter` converts the `ChatRequest` into an HTTP JSON payload, calls the REST API, and normalizes the response back into a `ChatResponse`.
6. **Experience Engine**: Extracts the text ("Hi there!"), wraps it in a layout card, calls Sarvam TTS to generate the audio, and builds the `ResponsePackage`.
7. **TV Dashboard**: Renders the text on screen and plays the synthesized audio.
