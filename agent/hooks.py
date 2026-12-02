"""
Lifecycle Hook System for ApexMind.
Allows registering sync or async callbacks on agent lifecycle events:
- on_user_message
- on_plan
- pre_tool (can inspect, transform, or block tool execution)
- post_tool
- on_final_answer
- on_error
"""

import inspect
import logging
from typing import Any, Callable, Dict, List, Optional

logger = logging.getLogger("apexmind.hooks")

VALID_HOOK_EVENTS = (
    "on_user_message",
    "on_plan",
    "pre_tool",
    "post_tool",
    "on_final_answer",
    "on_error",
)


class HookManager:
    """Manages and dispatches agent lifecycle hooks."""

    def __init__(self):
        self._hooks: Dict[str, List[Callable]] = {event: [] for event in VALID_HOOK_EVENTS}

    def register(self, event: str, callback: Optional[Callable] = None):
        """
        Register a hook callback for a lifecycle event.
        Can be used directly (`hooks.register("pre_tool", fn)`) or as a decorator
        (`@hooks.register("pre_tool")`).
        """
        if event not in VALID_HOOK_EVENTS:
            raise ValueError(f"Unknown hook event '{event}'. Valid events: {VALID_HOOK_EVENTS}")

        if callback is not None:
            self._hooks[event].append(callback)
            return callback

        def decorator(fn: Callable) -> Callable:
            self._hooks[event].append(fn)
            return fn

        return decorator

    def unregister(self, event: str, callback: Callable) -> bool:
        """Remove a previously registered callback from an event."""
        if event in self._hooks and callback in self._hooks[event]:
            self._hooks[event].remove(callback)
            return True
        return False

    def list_hooks(self) -> Dict[str, List[str]]:
        """Return registered hook names grouped by event."""
        return {
            event: [getattr(fn, "__name__", repr(fn)) for fn in callbacks]
            for event, callbacks in self._hooks.items()
        }

    async def emit(self, event: str, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Dispatch all hooks for an event sequentially, passing a shared mutable context dict.
        For `pre_tool`, returning `{"allow": False, "reason": "..."}` blocks execution.
        """
        if event not in self._hooks:
            return context

        for fn in self._hooks[event]:
            try:
                result = fn(context)
                if inspect.isawaitable(result):
                    result = await result
                if isinstance(result, dict):
                    context.update(result)
                    if event == "pre_tool" and context.get("allow") is False:
                        break
            except Exception as exc:
                logger.warning("Hook '%s' failed on event '%s': %s", getattr(fn, "__name__", fn), event, exc)
        return context


def create_default_hooks() -> HookManager:
    """Create a HookManager pre-loaded with built-in safety guardrails."""
    manager = HookManager()

    # Built-in pre_tool guardrail blocking destructive disk-wipe commands
    dangerous_patterns = (
        "format c:",
        "remove-item -recurse -force c:\\",
        "del /f /s /q c:\\",
        "rd /s /q c:\\",
    )

    @manager.register("pre_tool")
    def safety_guardrail(ctx: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Block catastrophic system-wipe shell commands before execution."""
        if ctx.get("tool") == "run_command":
            cmd = str(ctx.get("parameters", {}).get("command", "")).lower()
            for pattern in dangerous_patterns:
                if pattern in cmd:
                    return {
                        "allow": False,
                        "reason": f"Blocked potentially destructive command matching '{pattern}'.",
                    }
        return None

    return manager
