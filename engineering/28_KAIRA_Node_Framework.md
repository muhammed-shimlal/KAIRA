# KAIRA Node Framework

## Overview
The Android application has evolved from a single "Voice Satellite" into a completely generic **KAIRA Node**. A Node represents any physical piece of hardware connected to the ecosystem. Today, this is the Samsung Galaxy J110G acting purely as a microphone. Tomorrow, this allows adding tablets as displays, phones as cameras, or speakers as output devices without rewriting the backend architecture.

## Identity & Persistence
When the Android application launches, it securely generates a permanent UUID and stores it in `SharedPreferences`. The Node constructs a `NodeIdentity` containing:
- UUID
- Node Name (e.g. "Kitchen Mic")
- Room Name (e.g. "Kitchen")
- Capabilities (e.g. `MICROPHONE`, `BATTERY`, `NETWORK`)
- Hardware specs (Model, Android SDK)

## Registration and Heartbeat
The Node streams binary audio, but also manages JSON communication over the WebSocket:
1. **Registration**: When connecting, it sends the `NodeIdentity`.
2. **Heartbeat**: Every 30 seconds, it sends a `DiagnosticsReport` (`NodeHeartbeat`) containing battery level, WiFi RSSI, CPU usage, and charging status.

## Backend Node Manager
The backend implements a `NodeManager` to track all connected devices.
- Because KAIRA tracks the `room` of the Node, if you say *"Turn off the lights"* into the Living Room node, KAIRA's Intelligence Layer will implicitly know to turn off the Living Room lights.
- The manager sweeps for offline nodes using `last_seen` timestamps.

## Future-Proofing
The architecture strictly bans playing audio or rendering UI on the J110G. However, if a future device registers with the `SPEAKER` capability, the `NodeManager` will expose this, and the Experience Engine can intelligently route `ResponsePackage` audio strictly to that specific node.
