# Skill Framework Architecture

## Overview
The Skill Framework empowers KAIRA with practically infinite extensibility. Modeled heavily as a Plugin Architecture, skills are auto-discovered, meaning developers can drop a new python file into `backend/app/skills/plugins/` and KAIRA instantly supports it.

## Lifecycle
1. **Discovery**: `SkillLoader` uses `pkgutil` and `importlib` to scan the `plugins` folder, returning all classes inheriting from `Skill`.
2. **Initialization**: `SkillManager` iterates over the discovered classes, instantiates them, verifies they are `enabled`, calls their `.initialize()` method passing the global `SkillContext`, and stores them in the `SkillRegistry`.
3. **Execution**: The `Execution Engine` dispatches a task to the `SkillExecutor`. The executor locates the required skill in the registry, performs a `.can_execute()` pre-flight check, and invokes `.execute()`. 
4. **Health**: The system routinely polls `.health()` to ensure the backend or API services the skill depends on are active.

## Context
The `SkillContext` prevents arbitrary imports and globals. It acts as a strict dependency container given to every skill, ensuring the skill safely understands the `current_user`, `current_language`, and has access to the `ProviderManager` (e.g., to fetch weather data without maintaining its own HTTP client).

## Result Models
Every skill must return a strictly typed `SkillResult` (containing `SkillStatus`, `SkillOutput`, and `SkillExecutionMetrics`). This guarantees the Execution Engine handles uniform outputs regardless of whether the skill was a timer or a complex LLM conversation.

## Future Marketplace
Because skills are fully isolated object instances wrapped in a strict API contract, this architecture paves the way for a future "KAIRA Skill Marketplace", enabling secure 3rd-party skill side-loading.
