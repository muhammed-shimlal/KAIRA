# Experience Engine Architecture

## Overview
The Experience Engine defines **HOW** KAIRA responds to a user. While the Intelligence Layer decides *what* to do, the Experience Engine packages the outcome into a UI-neutral, strongly typed `ResponsePackage`. 

## Lifecycle
1. **Intake**: Receives the `SkillResult`, `Intent`, `RequestContext`, and `SafetyDecision`.
2. **Selection**: The `ExperienceSelector` analyzes the data type (e.g., Weather) and decides which `DashboardCard`s (e.g., `WeatherCard`, `MapCard`) are appropriate.
3. **Layout Resolution**: The `LayoutEngine` selects a specific `LayoutDefinition` (e.g., `WeatherLayout`) describing the high-level grid structure.
4. **Media & Voice**: `MediaSelector` isolates relevant safe images/videos (stripping out adult content via Family-Safe filtering), while `VoiceManager` extracts speech text and priority.
5. **Building**: The `ResponseBuilder` compiles all this into a `ResponsePackage`.
6. **Rendering**: The `Renderer` prepares the JSON output (never HTML) for the client.

## Dashboard Cards
Cards are reusable, modular objects: `TextCard`, `ImageCard`, `YouTubeCard`, `ComparisonCard`, etc. This allows the frontend (TV Dashboard / Android App) to maintain a predefined native UI library that renders these data objects beautifully and fast, avoiding webviews wherever possible.

## Family-Safe Filtering
The `MediaSelector` tightly integrates with the `SafetyDecision`. If a `SkillResult` contains media deemed unsafe, the selector explicitly excludes it from the `ResponsePackage`, guaranteeing a safe TV experience in the living room.
