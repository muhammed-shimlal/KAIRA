# Execution Engine

The Execution Engine is completely agnostic to business logic. It receives an `ExecutionPlan` from the Intelligence Layer and is strictly responsible for orchestrating its execution.

## Responsibilities
- Pipeline construction (sequential / parallel).
- Task scheduling and dependency resolution.
- Calling standard Task Executors.
- Tracking status, metrics, and progress.
- Broadcasting lifecycle events via the EventBus.
