"""
OpenCode-style Session & Trajectory Management.
Tracks conversation sessions, step history, tool execution telemetry, and persistent trajectories.
"""

import os
import json
import time
import uuid
from pathlib import Path
from typing import Dict, Any, List, Optional

STORAGE_DIR = Path(__file__).resolve().parent.parent / "storage"
SESSIONS_DIR = STORAGE_DIR / "sessions"
SESSIONS_DIR.mkdir(parents=True, exist_ok=True)


class SessionManager:
    def __init__(self, session_id: Optional[str] = None):
        self.session_id = session_id or str(uuid.uuid4())[:8]
        self.session_file = SESSIONS_DIR / f"session_{self.session_id}.json"
        self.created_at = time.time()
        self.events: List[Dict[str, Any]] = []
        self.tool_call_history: List[Dict[str, Any]] = []

    def log_event(self, event_type: str, data: Dict[str, Any]):
        """Record an event into the session trajectory."""
        entry = {
            "timestamp": time.time(),
            "type": event_type,
            "data": data
        }
        self.events.append(entry)
        self.save()

    def record_tool_call(self, tool_name: str, parameters: dict) -> bool:
        """
        Record tool call and detect repetitive loops (OpenCode loop detection).
        Returns True if a repetitive loop is detected (3 identical calls in a row).
        """
        record = {"tool": tool_name, "parameters": parameters}
        self.tool_call_history.append(record)

        # Check last 3 calls
        if len(self.tool_call_history) >= 3:
            last_3 = self.tool_call_history[-3:]
            if last_3[0] == last_3[1] == last_3[2]:
                return True
        return False

    def save(self):
        """Persist session trajectory to disk."""
        try:
            payload = {
                "session_id": self.session_id,
                "created_at": self.created_at,
                "updated_at": time.time(),
                "event_count": len(self.events),
                "events": self.events
            }
            self.session_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        except Exception:
            pass

    @classmethod
    def list_sessions(cls) -> List[Dict[str, Any]]:
        """List past session trajectories."""
        results = []
        if not SESSIONS_DIR.exists():
            return []
        for f in SESSIONS_DIR.glob("session_*.json"):
            try:
                data = json.loads(f.read_text(encoding="utf-8"))
                results.append({
                    "session_id": data.get("session_id"),
                    "created_at": data.get("created_at"),
                    "event_count": data.get("event_count", 0),
                    "file": str(f)
                })
            except Exception:
                continue
        results.sort(key=lambda x: x.get("created_at", 0), reverse=True)
        return results
