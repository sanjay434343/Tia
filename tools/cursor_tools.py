"""
Cursor & Mouse control tools using PyAutoGUI.
"""

import time
import pyautogui

# Disable fail-safe crash while keeping safety bounds
pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0.05


def get_mouse_position() -> dict:
    """Get the current cursor (x, y) coordinates and screen resolution."""
    x, y = pyautogui.position()
    w, h = pyautogui.size()
    return {
        "status": "success",
        "cursor_x": x,
        "cursor_y": y,
        "screen_width": w,
        "screen_height": h,
        "message": f"Cursor is at ({x}, {y}) on screen {w}x{h}"
    }


def mouse_move(x: int, y: int, duration: float = 0.2) -> dict:
    """
    Move the mouse cursor smoothly to coordinates (x, y).
    :param x: Target X pixel coordinate
    :param y: Target Y pixel coordinate
    :param duration: Time in seconds for the movement
    """
    w, h = pyautogui.size()
    clamped_x = max(0, min(int(x), w - 1))
    clamped_y = max(0, min(int(y), h - 1))
    pyautogui.moveTo(clamped_x, clamped_y, duration=float(duration))
    return {
        "status": "success",
        "action": "mouse_move",
        "target": (clamped_x, clamped_y),
        "message": f"Moved cursor to ({clamped_x}, {clamped_y})"
    }


def mouse_click(button: str = "left", clicks: int = 1, interval: float = 0.1) -> dict:
    """
    Click mouse button at current position.
    :param button: 'left', 'right', or 'middle'
    :param clicks: Number of clicks (1 for single, 2 for double)
    :param interval: Time between clicks
    """
    button = button.lower()
    if button not in ("left", "right", "middle"):
        button = "left"
    pyautogui.click(button=button, clicks=int(clicks), interval=float(interval))
    pos = pyautogui.position()
    return {
        "status": "success",
        "action": "mouse_click",
        "button": button,
        "clicks": clicks,
        "position": (pos.x, pos.y),
        "message": f"Clicked {button} button {clicks} time(s) at {pos}"
    }


def mouse_double_click() -> dict:
    """Double-click left mouse button at current position."""
    pyautogui.doubleClick()
    pos = pyautogui.position()
    return {
        "status": "success",
        "action": "mouse_double_click",
        "position": (pos.x, pos.y),
        "message": f"Double-clicked left button at {pos}"
    }


def mouse_right_click() -> dict:
    """Right-click mouse button at current position (opens context menu)."""
    pyautogui.rightClick()
    pos = pyautogui.position()
    return {
        "status": "success",
        "action": "mouse_right_click",
        "position": (pos.x, pos.y),
        "message": f"Right-clicked at {pos}"
    }


def mouse_drag(to_x: int, to_y: int, duration: float = 0.4, button: str = "left") -> dict:
    """
    Drag mouse from current position to (to_x, to_y).
    :param to_x: Destination X coordinate
    :param to_y: Destination Y coordinate
    :param duration: Time in seconds
    :param button: 'left' or 'right'
    """
    w, h = pyautogui.size()
    clamped_x = max(0, min(int(to_x), w - 1))
    clamped_y = max(0, min(int(to_y), h - 1))
    pyautogui.dragTo(clamped_x, clamped_y, duration=float(duration), button=button)
    return {
        "status": "success",
        "action": "mouse_drag",
        "destination": (clamped_x, clamped_y),
        "message": f"Dragged mouse to ({clamped_x}, {clamped_y})"
    }


def mouse_scroll(clicks: int = 3) -> dict:
    """
    Scroll vertical mouse wheel.
    :param clicks: Positive for scrolling up, negative for scrolling down
    """
    pyautogui.scroll(int(clicks))
    direction = "up" if int(clicks) > 0 else "down"
    return {
        "status": "success",
        "action": "mouse_scroll",
        "clicks": clicks,
        "message": f"Scrolled {direction} by {abs(int(clicks))} clicks"
    }
