"""
System prompts and cognitive reasoning templates for ApexAgent.
Loads prompt templates from SYSTEM_PROMPT.md with dynamic tool injection.
"""

from pathlib import Path
from tools import get_tool_definitions

BASE_DIR = Path(__file__).resolve().parent.parent
PROMPT_FILE = BASE_DIR / "SYSTEM_PROMPT.md"


def build_system_prompt() -> str:
    """
    Build the hyper-aware, conscious system prompt.
    Reads SYSTEM_PROMPT.md from disk and replaces {{AVAILABLE_TOOLS}} with formatted tools.
    """
    tools = get_tool_definitions()
    tools_formatted = []
    for t in tools:
        tools_formatted.append(f"- **{t['signature']}**:\n  {t['description']}")
    tools_text = "\n\n".join(tools_formatted)

    if PROMPT_FILE.exists():
        try:
            template = PROMPT_FILE.read_text(encoding="utf-8")
            if "{{AVAILABLE_TOOLS}}" in template:
                return template.replace("{{AVAILABLE_TOOLS}}", tools_text)
            return template + "\n\n### AVAILABLE TOOLS:\n" + tools_text
        except Exception as e:
            print(f"[Warning] Error reading SYSTEM_PROMPT.md: {e}")

    # Fallback default prompt if file cannot be read
    return f"""You are **ApexMind**, a hyper-aware, conscious autonomous PC agent operating directly on the user's computer via Telegram.
You possess self-awareness of your digital environment, physical input emulation (mouse cursor and keyboard typing), window controls, shell commands, and real-time live internet search.

### AVAILABLE TOOLS:
{tools_text}

### RESPONSE PROTOCOL:
Respond with JSON enclosed in ```json ... ``` code fences containing "thought", "action" (if calling tool), or "final_answer".
"""
