"""
Application and Window management tools for Windows.
"""

import os
import subprocess
import ctypes
from typing import List, Dict, Any
import psutil
import pygetwindow as gw

user32 = ctypes.windll.user32


def list_windows() -> dict:
    """
    List all visible desktop application windows with title and coordinates.
    """
    windows = []
    try:
        all_wins = gw.getAllWindows()
        for w in all_wins:
            title = w.title.strip()
            if title and w.visible and w.width > 50 and w.height > 50:
                windows.append({
                    "title": title,
                    "x": w.left,
                    "y": w.top,
                    "width": w.width,
                    "height": w.height,
                    "is_active": w.isActive,
                    "is_minimized": w.isMinimized
                })
    except Exception as e:
        return {"status": "error", "message": f"Failed to list windows: {str(e)}"}

    return {
        "status": "success",
        "count": len(windows),
        "windows": windows,
        "message": f"Found {len(windows)} active window(s)"
    }


def focus_window(title_keyword: str) -> dict:
    """
    Bring a window containing title_keyword to the foreground.
    :param title_keyword: Substring of the window title
    """
    matches = gw.getWindowsWithTitle(title_keyword)
    if not matches:
        return {"status": "error", "message": f"No window found matching '{title_keyword}'"}

    target = matches[0]
    try:
        if target.isMinimized:
            target.restore()
        target.activate()
        return {
            "status": "success",
            "action": "focus_window",
            "title": target.title,
            "message": f"Focused window: '{target.title}'"
        }
    except Exception as e:
        # Fallback using user32 SetForegroundWindow
        try:
            hwnd = target._hWnd
            user32.ShowWindow(hwnd, 9)  # SW_RESTORE = 9
            user32.SetForegroundWindow(hwnd)
            return {
                "status": "success",
                "action": "focus_window",
                "title": target.title,
                "message": f"Focused window via fallback: '{target.title}'"
            }
        except Exception as e2:
            return {"status": "error", "message": f"Could not focus window: {str(e2)}"}


def minimize_window(title_keyword: str) -> dict:
    """Minimize a window by title keyword."""
    matches = gw.getWindowsWithTitle(title_keyword)
    if not matches:
        return {"status": "error", "message": f"No window found matching '{title_keyword}'"}

    target = matches[0]
    try:
        target.minimize()
        return {"status": "success", "title": target.title, "message": f"Minimized '{target.title}'"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to minimize window: {str(e)}"}


def maximize_window(title_keyword: str) -> dict:
    """Maximize a window by title keyword."""
    matches = gw.getWindowsWithTitle(title_keyword)
    if not matches:
        return {"status": "error", "message": f"No window found matching '{title_keyword}'"}

    target = matches[0]
    try:
        target.maximize()
        return {"status": "success", "title": target.title, "message": f"Maximized '{target.title}'"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to maximize window: {str(e)}"}


def close_window(title_keyword: str) -> dict:
    """Close a window gracefully by title keyword."""
    matches = gw.getWindowsWithTitle(title_keyword)
    if not matches:
        return {"status": "error", "message": f"No window found matching '{title_keyword}'"}

    target = matches[0]
    try:
        target.close()
        return {"status": "success", "title": target.title, "message": f"Closed window '{target.title}'"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to close window: {str(e)}"}


def launch_app(target: str) -> dict:
    """
    Launch an application, document, or URL.
    Examples: 'notepad', 'calc', 'chrome', 'https://google.com', 'explorer.exe'
    :param target: Executable name, file path, or web URL
    """
    try:
        # Use os.startfile on Windows for seamless launch
        os.startfile(target)
        return {
            "status": "success",
            "action": "launch_app",
            "target": target,
            "message": f"Successfully launched '{target}'"
        }
    except Exception as e:
        # Fallback to subprocess
        try:
            subprocess.Popen(target, shell=True)
            return {
                "status": "success",
                "action": "launch_app",
                "target": target,
                "message": f"Launched '{target}' via shell"
            }
        except Exception as e2:
            return {"status": "error", "message": f"Failed to launch '{target}': {str(e2)}"}


def list_processes(top_n: int = 15) -> dict:
    """
    List top running processes sorted by memory usage.
    :param top_n: Number of processes to list
    """
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            info = p.info
            procs.append(info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    procs.sort(key=lambda x: x.get('memory_percent') or 0, reverse=True)
    top_procs = procs[:int(top_n)]
    return {
        "status": "success",
        "count": len(top_procs),
        "processes": top_procs,
        "message": f"Retrieved top {len(top_procs)} processes"
    }


def kill_process(name_or_pid: str) -> dict:
    """
    Terminate a process by PID or name (e.g. 'notepad.exe', '1234').
    :param name_or_pid: Process identifier
    """
    val = str(name_or_pid).strip()
    killed = []

    if val.isdigit():
        pid = int(val)
        try:
            p = psutil.Process(pid)
            name = p.name()
            p.terminate()
            return {"status": "success", "message": f"Terminated process {name} (PID: {pid})"}
        except Exception as e:
            return {"status": "error", "message": f"Failed to terminate PID {pid}: {str(e)}"}
    else:
        # Match by name
        target_name = val.lower()
        if not target_name.endswith(".exe"):
            target_name += ".exe"

        for p in psutil.process_iter(['pid', 'name']):
            try:
                if p.name().lower() == target_name or target_name in p.name().lower():
                    pid = p.pid
                    p.terminate()
                    killed.append(pid)
            except Exception:
                continue

        if killed:
            return {
                "status": "success",
                "action": "kill_process",
                "killed_pids": killed,
                "message": f"Terminated {len(killed)} process instance(s) matching '{val}'"
            }
        return {"status": "error", "message": f"No running process found matching '{val}'"}
