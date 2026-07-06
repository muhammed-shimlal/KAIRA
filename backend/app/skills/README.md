# Skill Framework

This framework utilizes a Plugin-based architecture to seamlessly map capabilities into the KAIRA system. 
Each Skill is completely decoupled, living inside `backend/app/skills/plugins/`, and is automatically discovered via `importlib` during boot.

The Intelligence Layer and Execution Engine never know how a skill is implemented, they merely route tasks to the `SkillExecutor`.
