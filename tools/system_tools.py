"""
System monitoring, shell execution, and hardware controls.
"""

import os
import time
import platform
import subprocess
import psutil
import pyperclip
import pyautogui


def get_system_stats() -> dict:
    """
    Get detailed real-time health and resource statistics of the PC.
    """
    cpu_percent = psutil.cpu_percent(interval=0.1)
    cpu_count = psutil.cpu_count(logical=True)

    mem = psutil.virtual_memory()
    disk = psutil.disk_usage(os.getenv("SystemDrive", "C:") + "\\")

    battery_info = "N/A (Desktop/AC)"
    battery = psutil.sensors_battery()
    if battery:
        battery_info = f"{battery.percent}% ({'Plugged In' if battery.power_plugged else 'On Battery'})"

    boot_time = psutil.boot_time()
    uptime_seconds = time.time() - boot_time
    hours, remainder = divmod(int(uptime_seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    uptime_str = f"{hours}h {minutes}m {seconds}s"

    return {
        "status": "success",
        "os": f"{platform.system()} {platform.release()} (Build {platform.version()})",
        "cpu_usage": f"{cpu_percent}% ({cpu_count} cores)",
        "ram_usage": f"{mem.percent}% ({mem.used // (1024**2)}MB / {mem.total // (1024**2)}MB)",
        "disk_free": f"{disk.free // (1024**3)}GB free of {disk.total // (1024**3)}GB ({disk.percent}% used)",
        "battery": battery_info,
        "uptime": uptime_str,
        "message": f"CPU: {cpu_percent}%, RAM: {mem.percent}%, Disk: {disk.percent}% used, Uptime: {uptime_str}"
    }


def run_command(command: str, timeout: int = 25) -> dict:
    """
    Run a terminal command (PowerShell or CMD) and capture stdout/stderr.
    :param command: Shell command to execute
    :param timeout: Maximum execution time in seconds
    """
    try:
        proc = subprocess.run(
            ["powershell.exe", "-NoProfile", "-Command", command],
            capture_output=True,
            text=True,
            timeout=int(timeout)
        )
        stdout = proc.stdout.strip()
        stderr = proc.stderr.strip()
        exit_code = proc.returncode

        return {
            "status": "success" if exit_code == 0 else "error",
            "exit_code": exit_code,
            "stdout": stdout[:3000] if len(stdout) > 3000 else stdout,
            "stderr": stderr[:1500] if len(stderr) > 1500 else stderr,
            "message": stdout if stdout else (stderr if stderr else "Command executed with code 0")
        }
    except subprocess.TimeoutExpired:
        return {"status": "error", "message": f"Command timed out after {timeout} seconds"}
    except Exception as e:
        return {"status": "error", "message": f"Command execution failed: {str(e)}"}


def get_clipboard() -> dict:
    """Read current text from system clipboard."""
    try:
        content = pyperclip.paste()
        return {
            "status": "success",
            "content": content,
            "message": f"Clipboard: '{content[:100]}...'" if len(content) > 100 else f"Clipboard: '{content}'"
        }
    except Exception as e:
        return {"status": "error", "message": f"Could not read clipboard: {str(e)}"}


def set_clipboard(text: str) -> dict:
    """Set system clipboard content to specified text."""
    try:
        pyperclip.copy(text)
        return {
            "status": "success",
            "message": f"Copied {len(text)} character(s) to clipboard"
        }
    except Exception as e:
        return {"status": "error", "message": f"Could not set clipboard: {str(e)}"}


def control_volume(action: str, steps: int = 5) -> dict:
    """
    Control Windows audio volume.
    :param action: 'up', 'down', or 'mute'
    :param steps: Number of increments for up/down
    """
    action = action.lower().strip()
    if action == "up":
        for _ in range(int(steps)):
            pyautogui.press("volumeup")
        return {"status": "success", "message": f"Increased volume by {steps} steps"}
    elif action == "down":
        for _ in range(int(steps)):
            pyautogui.press("volumedown")
        return {"status": "success", "message": f"Decreased volume by {steps} steps"}
    elif action in ("mute", "unmute"):
        pyautogui.press("volumemute")
        return {"status": "success", "message": "Toggled volume mute"}
    else:
        return {"status": "error", "message": "Action must be 'up', 'down', or 'mute'"}
