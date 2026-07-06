# KAIRA End-to-End Integration

## Complete System Flow
The architecture is completely free of mocks and utilizes production-ready protocols. 

1. **Android Node**: Uses `AudioRecord` to stream 16000Hz 16-bit PCM Mono audio in 20ms chunks directly into a raw binary WebSocket using `Java-WebSocket 1.5.3`. No `MediaRecorder` or HTTP upload overhead is involved.
2. **Backend VAD**: The `/ws/node/audio` FastAPI endpoint accepts the binary chunks. The `RMSEnergyVAD` calculates root-mean-square audio energy in real-time. When it detects speech start and subsequent silence, it flushes the buffer to the STT.
3. **STT & TTS**: Both `SarvamSpeechProvider` implementations hit real HTTP endpoints using the `CredentialManager`.
4. **AudioManager**: Instead of flooding the WebSocket with massive Base64 strings, TTS byte-streams are stored in the `AudioManager`. A unique `audio_id` (MD5 hash of the text) is generated. This natively provides caching for repeated responses.
5. **Experience Engine & TV Dashboard**: The dashboard receives the `ResponsePackage` containing only the `audio_id`. It dynamically maps `<audio src="http://backend/audio/audio_id">`, forcing the TV to fetch and play the audio instantly over the local network. 

No mocks. Every module compiles and interacts securely.
