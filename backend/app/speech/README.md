# Speech Pipeline

This module is responsible for capturing raw PCM audio from the Android Voice Satellite via WebSockets, detecting Voice Activity, coordinating transcription, and executing the Intelligence Layer.

Crucially, **this pipeline never plays audio**. It wraps the final TTS output inside a `ResponsePackage`, which is sent to the TV Dashboard. The TV is the sole output device for visual and audio responses in Version 1.0.
