# Turion API Reference

This document outlines the public Python API and configuration schema for Turion.

## Core Engine (`turion.core`)

### `TurionEngine`
The primary orchestration class for executing Turion workflows.

```python
from turion.core import TurionEngine

engine = TurionEngine(config={"mode": "strict", "max_workers": 4})
result = engine.execute(task_name="analyze", payload={"target": "./src"})
print(result.status)  # "success"
```

#### Methods

| Method | Parameters | Returns | Description |
| :--- | :--- | :--- | :--- |
| `__init__` | `config: dict \| None` | `None` | Initializes the engine with optional config overrides. |
| `execute` | `task_name: str, payload: dict` | `ExecutionResult` | Runs a registered task and returns structured metadata. |
| `register_hook` | `event: str, callback: Callable` | `None` | Attaches a custom listener to lifecycle events. |
| `health_check` | `None` | `dict` | Verifies runtime dependencies and engine readiness. |

## `ExecutionResult` Schema

```json
{
  "task": "analyze",
  "status": "success",
  "duration_ms": 142,
  "metadata": {
    "processed_items": 24,
    "warnings": 0
  }
}
```
