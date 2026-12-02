"""
Deep Windows OS controls, PowerShell WMI queries, Services, and Registry.
"""

import os
import sys
import ctypes
import subprocess
import json

user32 = ctypes.windll.user32


def win_lock_workstation() -> dict:
    """Lock the Windows workstation immediately (Win+L)."""
    user32.LockWorkStation()
    return {"status": "success", "message": "Workstation locked."}


def win_sleep_computer() -> dict:
    """Put PC to sleep (standby)."""
    subprocess.run(["rundll32.exe", "powrprof.dll,SetSuspendState", "0,1,0"])
    return {"status": "success", "message": "Triggered PC sleep mode."}


def win_hibernate_computer() -> dict:
    """Hibernate PC."""
    subprocess.run(["shutdown", "/h"])
    return {"status": "success", "message": "Triggered PC hibernation."}


def win_shutdown_computer(delay_seconds: int = 60) -> dict:
    """Schedule PC shutdown after delay in seconds."""
    subprocess.run(["shutdown", "/s", "/t", str(int(delay_seconds))])
    return {"status": "success", "message": f"Shutdown scheduled in {delay_seconds} seconds."}


def win_restart_computer(delay_seconds: int = 60) -> dict:
    """Schedule PC reboot/restart after delay in seconds."""
    subprocess.run(["shutdown", "/r", "/t", str(int(delay_seconds))])
    return {"status": "success", "message": f"Reboot scheduled in {delay_seconds} seconds."}


def win_abort_shutdown() -> dict:
    """Abort a pending scheduled shutdown or restart."""
    subprocess.run(["shutdown", "/a"])
    return {"status": "success", "message": "Scheduled shutdown aborted."}


def win_empty_recycle_bin() -> dict:
    """Empty Windows Recycle Bin for all drives."""
    # SHERB_NOCONFIRMATION = 0x00000001; SHERB_NOPROGRESSUI = 0x00000002; SHERB_NOSOUND = 0x00000004
    ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 7)
    return {"status": "success", "message": "Recycle Bin emptied."}


def win_popup_message_box(title: str, text: str) -> dict:
    """Show a native Windows alert message box popup."""
    # MB_OK | MB_ICONINFORMATION = 0x40
    ctypes.windll.user32.MessageBoxW(0, text, title, 0x40)
    return {"status": "success", "message": f"Displayed popup: '{title}'"}


def win_play_system_sound(sound_type: str = "asterisk") -> dict:
    """Play a Windows system sound (asterisk, exclamation, hand, question)."""
    sounds = {
        "asterisk": 0x40,
        "exclamation": 0x30,
        "hand": 0x10,
        "question": 0x20
    }
    flag = sounds.get(sound_type.lower(), 0x40)
    user32.MessageBeep(flag)
    return {"status": "success", "message": f"Played system sound '{sound_type}'"}


def win_get_bios_info() -> dict:
    """Query BIOS serial number, manufacturer, and version via PowerShell."""
    cmd = "Get-CimInstance Win32_BIOS | Select-Object Manufacturer, Name, Version, SerialNumber | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    try:
        data = json.loads(res.stdout)
        return {"status": "success", "bios": data, "message": f"{data.get('Manufacturer')} {data.get('Name')}"}
    except Exception:
        return {"status": "success", "raw": res.stdout.strip(), "message": res.stdout[:200]}


def win_get_motherboard_info() -> dict:
    """Query Motherboard manufacturer and product model."""
    cmd = "Get-CimInstance Win32_BaseBoard | Select-Object Manufacturer, Product, SerialNumber | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    try:
        data = json.loads(res.stdout)
        return {"status": "success", "motherboard": data, "message": f"{data.get('Manufacturer')} {data.get('Product')}"}
    except Exception:
        return {"status": "success", "raw": res.stdout.strip(), "message": res.stdout[:200]}


def win_get_gpu_info() -> dict:
    """Query GPU model and driver version."""
    cmd = "Get-CimInstance Win32_VideoController | Select-Object Name, DriverVersion, VideoProcessor | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    try:
        data = json.loads(res.stdout)
        return {"status": "success", "gpu": data, "message": str(data)}
    except Exception:
        return {"status": "success", "raw": res.stdout.strip(), "message": res.stdout[:200]}


def win_get_os_detailed_version() -> dict:
    """Get full Windows build number, edition, and install date."""
    cmd = "Get-CimInstance Win32_OperatingSystem | Select-Object Caption, Version, BuildNumber, OSArchitecture, InstallDate | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    try:
        data = json.loads(res.stdout)
        return {"status": "success", "os_details": data, "message": f"{data.get('Caption')} Build {data.get('BuildNumber')}"}
    except Exception:
        return {"status": "success", "raw": res.stdout.strip(), "message": res.stdout[:200]}


def win_get_current_username() -> dict:
    """Get current logged in Windows user account name."""
    user = os.getlogin()
    return {"status": "success", "username": user, "message": f"User: {user}"}


def win_get_computer_name() -> dict:
    """Get computer hostname."""
    name = os.getenv("COMPUTERNAME", "Unknown")
    return {"status": "success", "computer_name": name, "message": f"Computer: {name}"}


def win_list_environment_variables() -> dict:
    """List system and user environment variables."""
    return {"status": "success", "count": len(os.environ), "variables": dict(os.environ), "message": f"{len(os.environ)} environment variables"}


def win_get_environment_variable(name: str) -> dict:
    """Get value of a specific environment variable."""
    val = os.getenv(name)
    return {"status": "success", "name": name, "value": val, "message": f"{name}={val}"}


def win_open_task_manager() -> dict:
    """Launch Windows Task Manager."""
    subprocess.Popen("taskmgr.exe")
    return {"status": "success", "message": "Task Manager launched."}


def win_open_control_panel() -> dict:
    """Launch Windows Control Panel."""
    subprocess.Popen("control.exe")
    return {"status": "success", "message": "Control Panel launched."}


def win_open_settings() -> dict:
    """Launch Windows Settings app."""
    os.startfile("ms-settings:")
    return {"status": "success", "message": "Windows Settings launched."}


def win_open_device_manager() -> dict:
    """Launch Windows Device Manager."""
    subprocess.Popen("devmgmt.msc", shell=True)
    return {"status": "success", "message": "Device Manager launched."}


def win_open_disk_management() -> dict:
    """Launch Windows Disk Management."""
    subprocess.Popen("diskmgmt.msc", shell=True)
    return {"status": "success", "message": "Disk Management launched."}


def win_open_event_viewer() -> dict:
    """Launch Windows Event Viewer."""
    subprocess.Popen("eventvwr.msc", shell=True)
    return {"status": "success", "message": "Event Viewer launched."}


def win_open_resource_monitor() -> dict:
    """Launch Windows Resource Monitor."""
    subprocess.Popen("resmon.exe")
    return {"status": "success", "message": "Resource Monitor launched."}


def win_open_file_explorer(path: str = "C:\\") -> dict:
    """Launch Windows File Explorer at path."""
    os.startfile(path)
    return {"status": "success", "message": f"Opened Explorer at {path}"}


def win_open_snipping_tool() -> dict:
    """Launch Windows Snipping Tool."""
    subprocess.Popen("snippingtool.exe")
    return {"status": "success", "message": "Snipping Tool launched."}


def win_restart_windows_explorer() -> dict:
    """Restart Windows Explorer shell (explorer.exe)."""
    subprocess.run(["taskkill", "/f", "/im", "explorer.exe"], capture_output=True)
    subprocess.Popen("explorer.exe")
    return {"status": "success", "message": "Explorer.exe restarted."}


def win_list_services(limit: int = 25) -> dict:
    """List Windows background services and states."""
    cmd = f"Get-Service | Select-Object -First {int(limit)} Name, DisplayName, Status | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    try:
        data = json.loads(res.stdout)
        return {"status": "success", "services": data, "message": f"Retrieved services"}
    except Exception:
        return {"status": "success", "raw": res.stdout.strip(), "message": res.stdout[:200]}


def win_get_service_status(service_name: str) -> dict:
    """Get status of specific Windows service."""
    cmd = f"Get-Service -Name '{service_name}' | Select-Object Name, DisplayName, Status | ConvertTo-Json"
    res = subprocess.run(["powershell", "-NoProfile", "-Command", cmd], capture_output=True, text=True)
    try:
        data = json.loads(res.stdout)
        return {"status": "success", "service": data, "message": f"Service {service_name}: {data.get('Status')}"}
    except Exception as e:
        return {"status": "error", "message": f"Could not find service '{service_name}': {e}"}
