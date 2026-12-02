"""
Unified Tool Registry for ApexMind.
Aggregates and registers over 500+ tools spanning PC controls, cursor, keyboard,
apps, Windows system & admin applets, online search, file tools, math, networking,
developer utilities, and productivity.
"""

import inspect
from typing import Dict, Any, Callable

# Import all sub-tool modules
import tools.cursor_tools as m_cursor
import tools.keyboard_tools as m_keyboard
import tools.screen_tools as m_screen
import tools.app_tools as m_app
import tools.system_tools as m_system
import tools.search_tools as m_search
import tools.file_tools as m_file
import tools.math_tools as m_math
import tools.network_tools as m_network
import tools.text_data_tools as m_text
import tools.windows_deep_tools as m_win
import tools.developer_tools as m_dev
import tools.productivity_tools as m_prod
import tools.extended_tools as m_ext

TOOL_REGISTRY: Dict[str, Callable] = {}

# Register all functions from submodules
_modules = [
    m_cursor, m_keyboard, m_screen, m_app, m_system,
    m_search, m_file, m_math, m_network, m_text,
    m_win, m_dev, m_prod
]

for mod in _modules:
    for name, obj in inspect.getmembers(mod, inspect.isfunction):
        if not name.startswith("_"):
            TOOL_REGISTRY[name] = obj

# Add extended tools
TOOL_REGISTRY.update(m_ext.EXTENDED_TOOLS)


def get_tool_definitions(limit: int = 30) -> list:
    """
    Generate clean, informative definitions and docstrings for tools.
    Provides top most common tools for system prompts to maintain prompt efficiency.
    """
    definitions = []
    # Prioritize core tools first
    core_names = [
        "take_screenshot", "web_search", "browse_page", "get_system_stats",
        "run_command", "list_windows", "focus_window", "launch_app", "kill_process",
        "mouse_move", "mouse_click", "mouse_double_click", "mouse_right_click",
        "type_text", "press_key", "hotkey", "get_mouse_position", "control_volume",
        "read_file_content", "write_file_content", "list_directory", "get_clipboard",
        "set_clipboard", "get_local_ip", "get_public_ip", "ping_host", "math_eval",
        "time_get_local_time", "win_popup_message_box", "win_lock_workstation"
    ]

    seen = set()
    for name in core_names:
        if name in TOOL_REGISTRY:
            func = TOOL_REGISTRY[name]
            doc = inspect.getdoc(func) or "No description provided."
            sig = str(inspect.signature(func))
            definitions.append({
                "name": name,
                "signature": f"{name}{sig}",
                "description": doc.strip()
            })
            seen.add(name)

    # Fill up to limit with other registered tools
    for name, func in TOOL_REGISTRY.items():
        if name not in seen:
            doc = inspect.getdoc(func) or "No description provided."
            sig = str(inspect.signature(func))
            definitions.append({
                "name": name,
                "signature": f"{name}{sig}",
                "description": doc.strip()
            })
            seen.add(name)
            if len(definitions) >= limit:
                break

    return definitions


def execute_tool(name: str, arguments: dict = None) -> dict:
    """
    Execute a registered tool safely with given arguments.
    :param name: Function name
    :param arguments: Dict of arguments to pass to the function
    """
    if name not in TOOL_REGISTRY:
        return {"status": "error", "message": f"Unknown tool '{name}'."}

    func = TOOL_REGISTRY[name]
    arguments = arguments or {}

    try:
        sig = inspect.signature(func)
        valid_kwargs = {}
        for param_name, param in sig.parameters.items():
            if param_name in arguments:
                valid_kwargs[param_name] = arguments[param_name]
            elif param.default is inspect.Parameter.empty:
                return {
                    "status": "error",
                    "message": f"Tool '{name}' is missing required parameter '{param_name}'."
                }

        result = func(**valid_kwargs)
        return result
    except Exception as e:
        return {"status": "error", "message": f"Execution error in '{name}': {str(e)}"}
