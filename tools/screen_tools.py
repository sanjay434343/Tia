"""
Screen capture and display inspection tools.
"""

import time
from pathlib import Path
import pyautogui
from PIL import Image
from config import SCREENSHOTS_DIR


def get_screen_resolution() -> dict:
    """Get the primary monitor width and height."""
    w, h = pyautogui.size()
    return {
        "status": "success",
        "width": w,
        "height": h,
        "message": f"Primary display resolution: {w}x{h}"
    }


def take_screenshot(filename: str = None, region: list = None) -> dict:
    """
    Capture a screenshot of the entire screen or a specific region and save it.
    :param filename: Optional filename. If omitted, generates timestamped name.
    :param region: Optional [x, y, width, height] bounding box.
    :return: Dictionary containing file path and dimensions.
    """
    if not filename:
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"

    output_path = SCREENSHOTS_DIR / filename

    if region and len(region) == 4:
        im = pyautogui.screenshot(region=(int(region[0]), int(region[1]), int(region[2]), int(region[3])))
    else:
        im = pyautogui.screenshot()

    im.save(str(output_path), "PNG")
    w, h = im.size

    return {
        "status": "success",
        "action": "screenshot",
        "file_path": str(output_path),
        "filename": filename,
        "width": w,
        "height": h,
        "message": f"Screenshot saved to {output_path.name} ({w}x{h})"
    }
