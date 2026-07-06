# Speech Pipeline Architecture

## Overview
The Speech Pipeline represents KAIRA's ears. It safely ingests real-time audio streams from the Android app (Voice Satellite) over a high-speed WebSocket connection, orchestrates the entire intelligence chain, and produces a `ResponsePackage` destined for the TV Dashboard.

## Hardware Separation
- **Input (Ears)**: The Android smartphone captures PCM16 audio. It acts strictly as a dumb microphone and never runs inference or plays audio itself.
- **Output (Mouth/Display)**: The TV Dashboard receives the `ResponsePackage`. It renders the visual dashboard cards, and plays the `speech_audio_reference` through the high-quality TV speakers.

## Pipeline Lifecycle
1. **WebSocket Stream**: Android connects via `SpeechWebSocketManager`. Continuous `AudioChunk` packets flow in.
2. **Buffer & VAD**: The `CircularAudioBuffer` collects frames. The `VoiceActivityDetector` listens. When voice is detected, `SPEECH_DETECTED` is fired, and recording begins.
3. **STT (Transcription)**: The captured bytes are sent to the `SpeechRecognizer` (Provider Layer).
4. **Intelligence Flow**: The transcript is forwarded to the Intelligence Layer. It makes a plan, executes via the Execution Engine, retrieves data using the Skill Framework, and creates a payload.
5. **TTS & Experience**: The payload hits the Experience Engine. It decides the layout and requests speech synthesis from `SpeechSynthesizer`.
6. **Delivery**: The audio binary is wrapped into a `ResponsePackage` (or stored with a reference URL) and delivered to the TV.

## Future Offline Recognition
The STT and TTS interfaces are strictly decoupled. While V1.0 might call Sarvam AI via the internet, future versions can effortlessly swap the provider for a local, offline whisper instance running natively on the KAIRA Mini PC, without changing a single line of this architecture.
