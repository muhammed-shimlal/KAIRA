# Android Voice Satellite

## Overview
The Android application for KAIRA acts strictly as a "Voice Satellite". It is designed specifically for an old Samsung Galaxy J1 (Android 4.4.4 KitKat) to act exclusively as a high-fidelity, always-on microphone.

## Design Philosophy
**The Phone is only the ears.**
The KAIRA system runs on the backend. The phone does **not** process speech-to-text, it does **not** do text-to-speech, and it does **not** render any UI cards or responses. The TV Dashboard does the rendering and plays the audio out of the TV speakers.

## Technical Specifications
- **Language**: Pure Java (No Kotlin).
- **Architecture**: `AudioRecord` fetching 20ms chunks of 16000Hz PCM16 Mono audio.
- **Transport**: Persistent WebSocket connection pushing binary arrays natively.
- **Power**: A `PARTIAL_WAKE_LOCK` is acquired so that the CPU remains active while the screen is off, allowing for 24/7 continuous microphone streaming without Android sleeping the process.
- **Lifecycle**: `BootCompletedReceiver` auto-starts the `VoiceSatelliteService` the moment the phone is turned on.

## Why no modern frameworks?
We avoided Kotlin, Jetpack Compose, and Material 3 to keep the memory footprint under 70MB. This guarantees that the Galaxy J1 will never crash due to an OOM exception after running continuously for days.
