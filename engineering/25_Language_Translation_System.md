# Language & Translation System

## Overview
KAIRA's true power lies in its native understanding of complex cultural and linguistic nuances. By decoupling the "Thinking Language" from the "Output Language", KAIRA leverages the immense reasoning capabilities of leading English-trained LLMs, without forcing the user to speak English.

## Architecture
- **LanguageDetector**: Automatically analyzes the incoming string. It identifies `primary_language` and explicitly tags if the query is `mixed_language` (e.g., mixing English words into Malayalam syntax).
- **TranslationManager**: Interfaces with the Provider Layer (e.g. `SarvamTranslationProvider`) to handle the heavy lifting. All results are heavily cached via `TranslationCache` to prevent redundant API calls and reduce latency.
- **ThinkingLanguageManager**: Determines the best language for the Intelligence Layer. If the user asks a deep philosophical question in Malayalam, the manager forces the pipeline to translate it to English, reason in English, and translate the final answer back to Malayalam before passing it to the TTS engine.

## Flow Example
1. User: *"Enikku oru alarm vekkanam 7 am nu"* (Manglish/Malayalam).
2. STT outputs Malayalam text.
3. Intelligence Layer queries `LanguageDecision`.
4. `LanguageDetector` confirms Malayalam. `ThinkingLanguageManager` assigns English for reasoning.
5. `TranslationManager` calls Sarvam Translate: *"I need to set an alarm for 7 am."*
6. AI Provider (e.g., DeepSeek) reasons and calls the Alarm Skill.
7. AI Provider outputs: *"Alarm set for 7 am."*
8. `TranslationManager` translates output back: *"7 manikku alarm set cheythittundu."*
9. `ResponsePackage` is sent to the Experience Engine, wrapped in a localized card, and played aloud.
