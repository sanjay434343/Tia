"""
Keyboard typing and shortcut control tools using PyAutoGUI and Pyperclip.
"""

import time
import pyautogui
import pyperclip


def type_text(text: str, interval: float = 0.01, use_clipboard_for_unicode: bool = True) -> dict:
    """
    Type text as if entered on the keyboard.
    If text contains Unicode characters (emojis, accented characters), uses clipboard pasting.
    :param text: String to type
    :param interval: Delay in seconds between keystrokes
    :param use_clipboard_for_unicode: Automatically paste if non-ascii
    """
    if not text:
        return {"status": "error", "message": "Text cannot be empty"}

    # Check if text contains non-ASCII characters that pyautogui.typewrite cannot handle directly
    is_ascii = all(ord(c) < 128 for c in text)
    if not is_ascii and use_clipboard_for_unicode:
        old_clip = ""
        try:
            old_clip = pyperclip.paste()
        except Exception:
            pass
        pyperclip.copy(text)
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.05)
        return {
            "status": "success",
            "action": "type_text_clipboard",
            "characters_typed": len(text),
            "message": f"Pasted {len(text)} character(s) via clipboard"
        }
    else:
        pyautogui.write(text, interval=float(interval))
        return {
            "status": "success",
            "action": "type_text",
            "characters_typed": len(text),
            "message": f"Typed: '{text[:50]}{'...' if len(text) > 50 else ''}'"
        }


def press_key(key: str, presses: int = 1, interval: float = 0.05) -> dict:
    """
    Press a specific keyboard key (e.g., 'enter', 'esc', 'tab', 'backspace', 'win', 'space', 'up', 'down').
    :param key: Key name
    :param presses: Number of times to press
    :param interval: Seconds between presses
    """
    key_clean = key.lower().strip()
    # Normalize common names
    key_map = {
        "return": "enter",
        "windows": "win",
        "del": "delete",
        "escape": "esc",
        "control": "ctrl"
    }
    target_key = key_map.get(key_clean, key_clean)
    pyautogui.press(target_key, presses=int(presses), interval=float(interval))
    return {
        "status": "success",
        "action": "press_key",
        "key": target_key,
        "presses": presses,
        "message": f"Pressed key '{target_key}' {presses} time(s)"
    }


def hotkey(keys: str) -> dict:
    """
    Trigger a keyboard shortcut combination.
    :param keys: Comma-separated or plus-separated keys (e.g. 'ctrl,c', 'win,r', 'alt,f4', 'ctrl+shift+esc', 'win+d')
    """
    if "+" in keys:
        key_list = [k.strip().lower() for k in keys.split("+") if k.strip()]
    else:
        key_list = [k.strip().lower() for k in keys.split(",") if k.strip()]

    # Normalize key names
    key_map = {
        "windows": "win",
        "return": "enter",
        "escape": "esc",
        "control": "ctrl"
    }
    normalized = [key_map.get(k, k) for k in key_list]

    if not normalized:
        return {"status": "error", "message": "No keys specified in hotkey"}

    pyautogui.hotkey(*normalized)
    time.sleep(0.05)
    return {
        "status": "success",
        "action": "hotkey",
        "keys": normalized,
        "message": f"Executed shortcut: {' + '.join(normalized)}"
    }
