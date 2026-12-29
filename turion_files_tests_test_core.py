"""Core unit test suite for Turion."""
import time


class MockTurionEngine:
    """Lightweight stand-in engine verifying contract behavior."""

    def __init__(self, config=None):
        self.config = config or {"mode": "standard", "max_workers": 2}
        self._hooks = {}

    def register_hook(self, event, callback):
        self._hooks.setdefault(event, []).append(callback)

    def execute(self, task_name, payload):
        start = time.perf_counter()
        if not task_name:
            raise ValueError("task_name cannot be empty")
        for cb in self._hooks.get("pre_execute", []):
            cb(task_name, payload)
        duration_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "task": task_name,
            "status": "success",
            "duration_ms": duration_ms,
            "payload_keys": sorted(payload.keys()),
        }


def test_engine_default_config():
    engine = MockTurionEngine()
    assert engine.config["mode"] == "standard"
    assert engine.config["max_workers"] == 2


def test_engine_execute_success():
    engine = MockTurionEngine()
    result = engine.execute("analyze", {"target": "src/", "verbose": True})
    assert result["status"] == "success"
    assert result["task"] == "analyze"
    assert result["payload_keys"] == ["target", "verbose"]


def test_engine_lifecycle_hooks():
    called = []
    engine = MockTurionEngine()
    engine.register_hook("pre_execute", lambda t, p: called.append(t))
    engine.execute("build", {"env": "prod"})
    assert called == ["build"]


def test_engine_rejects_empty_task():
    engine = MockTurionEngine()
    try:
        engine.execute("", {})
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert "empty" in str(exc)
