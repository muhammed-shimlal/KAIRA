# KAIRA TV Dashboard Architecture

## Overview
The KAIRA TV Dashboard is the primary visual and auditory interface of the AI Home Operating System. 
It is built strictly using **Vanilla HTML, CSS, and JavaScript** with no frameworks (No React, Vue, or Angular) to ensure absolute performance, zero overhead, and extremely fast boot times on low-power Smart TV hardware.

## Dashboard Architecture

### Theme and Design
The dashboard employs a premium **Deep forest green (`#0b1f14`) and Black** gradient, punctuated by **Gold (`#d4af37`) accents** and **Ivory text**. It makes heavy use of CSS glassmorphism (`backdrop-filter: blur()`) to create soft, elegant overlaps, similar to Apple tvOS or Samsung One UI.

### The AI Avatar & Voice Visualizer
Instead of a complex WebGL model, KAIRA uses a highly optimized CSS-animated glowing orb and ring (`#ai-avatar`). 
The `AvatarController` toggles CSS classes (`state-idle`, `state-listening`, `state-thinking`, `state-speaking`) which smoothly animates the UI using native CSS transforms. The Voice Visualizer consists of CSS-animated bouncing bars.

### ResponsePackage Renderer
The fundamental rule of the frontend is: **No Backend Logic.** 
The `DashboardWebSocketClient` receives a JSON `ResponsePackage` and passes it to the `ResponsePackageRenderer`.
The Renderer iterates through the `dashboard_cards` array and dynamically constructs standard HTML DOM nodes (like `TextCard` or `WeatherCard`), injecting them into the `cards-container`.

### Layout Engine
The dashboard switches its CSS Grid structure on the fly. When the `ResponsePackage` specifies a `dashboard_layout: "WeatherLayout"`, the `LayoutEngine` swaps the container's CSS class to `.layout-weather`, instantly reflowing the cards into the optimal aesthetic arrangement.

### TV Audio Playback
KAIRA hardware separates input and output. The Android phone is just a microphone. 
When the `ResponsePackage` arrives, it contains a `speech_audio_reference` (e.g., a URL to the Sarvam TTS output). The frontend `AudioPlayer` instantly injects this URL into a hidden `<audio id="tv-audio-player">` tag and plays it out of the TV's native speakers, while the Avatar smoothly transitions to the `state-speaking` animation.
