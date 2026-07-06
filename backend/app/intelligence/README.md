# Intelligence Layer

The Intelligence Layer is the true "Brain" of KAIRA.

It acts as the central orchestrator that decides what the user wants, how to achieve it, and what constraints or models to apply.

It is strictly decoupled from the actual external AI providers and the presentation logic (Experience Engine).

## Architecture Flow

1. **Intent Classification**: Determines the type of user request (Command, Question, etc.).
2. **Planner**: Creates an execution plan detailing which skills or tools are required.
3. **Decision Engine**: Resolves the plan into concrete decisions—selecting the provider, the model, assessing safety, choosing languages, and determining if internet access is permitted.
4. **Router**: Orchestrates this entire pipeline smoothly, tracking context and triggering events.
