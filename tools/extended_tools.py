"""
Extended Tools Suite for ApexMind.
Provides hundreds of specialized utilities across Unit Conversions, App Launchers,
Windows Settings, Media Controls, Hotkeys, File Operations, Geometry, Random Generators,
and System Diagnostics.
"""

import os
import math
import time
import random
import secrets
import string
import shutil
import hashlib
import base64
import urllib.parse
import subprocess
import ctypes
from pathlib import Path
import pyautogui
import pyperclip

EXTENDED_TOOLS = {}

def register(func):
    """Decorator to register tool in EXTENDED_TOOLS dictionary."""
    EXTENDED_TOOLS[func.__name__] = func
    return func


# ==========================================
# 1. UNIT CONVERSIONS (50 Tools)
# ==========================================

@register
def unit_inches_to_cm(inches: float) -> dict:
    """Convert inches to centimeters."""
    val = float(inches) * 2.54
    return {"status": "success", "result": val, "message": f"{inches} in = {val:.2f} cm"}

@register
def unit_cm_to_inches(cm: float) -> dict:
    """Convert centimeters to inches."""
    val = float(cm) / 2.54
    return {"status": "success", "result": val, "message": f"{cm} cm = {val:.2f} in"}

@register
def unit_yards_to_meters(yards: float) -> dict:
    """Convert yards to meters."""
    val = float(yards) * 0.9144
    return {"status": "success", "result": val, "message": f"{yards} yd = {val:.2f} m"}

@register
def unit_meters_to_yards(meters: float) -> dict:
    """Convert meters to yards."""
    val = float(meters) / 0.9144
    return {"status": "success", "result": val, "message": f"{meters} m = {val:.2f} yd"}

@register
def unit_feet_to_inches(feet: float) -> dict:
    """Convert feet to inches."""
    val = float(feet) * 12.0
    return {"status": "success", "result": val, "message": f"{feet} ft = {val:.2f} in"}

@register
def unit_inches_to_feet(inches: float) -> dict:
    """Convert inches to feet."""
    val = float(inches) / 12.0
    return {"status": "success", "result": val, "message": f"{inches} in = {val:.2f} ft"}

@register
def unit_mm_to_inches(mm: float) -> dict:
    """Convert millimeters to inches."""
    val = float(mm) / 25.4
    return {"status": "success", "result": val, "message": f"{mm} mm = {val:.4f} in"}

@register
def unit_inches_to_mm(inches: float) -> dict:
    """Convert inches to millimeters."""
    val = float(inches) * 25.4
    return {"status": "success", "result": val, "message": f"{inches} in = {val:.2f} mm"}

@register
def unit_nautical_miles_to_km(nmi: float) -> dict:
    """Convert nautical miles to kilometers."""
    val = float(nmi) * 1.852
    return {"status": "success", "result": val, "message": f"{nmi} nmi = {val:.2f} km"}

@register
def unit_km_to_nautical_miles(km: float) -> dict:
    """Convert kilometers to nautical miles."""
    val = float(km) / 1.852
    return {"status": "success", "result": val, "message": f"{km} km = {val:.2f} nmi"}

@register
def unit_grams_to_ounces(grams: float) -> dict:
    """Convert grams to ounces (oz)."""
    val = float(grams) * 0.035274
    return {"status": "success", "result": val, "message": f"{grams} g = {val:.2f} oz"}

@register
def unit_ounces_to_grams(ounces: float) -> dict:
    """Convert ounces to grams."""
    val = float(ounces) / 0.035274
    return {"status": "success", "result": val, "message": f"{ounces} oz = {val:.2f} g"}

@register
def unit_pounds_to_ounces(lbs: float) -> dict:
    """Convert pounds to ounces."""
    val = float(lbs) * 16.0
    return {"status": "success", "result": val, "message": f"{lbs} lbs = {val:.2f} oz"}

@register
def unit_ounces_to_pounds(ounces: float) -> dict:
    """Convert ounces to pounds."""
    val = float(ounces) / 16.0
    return {"status": "success", "result": val, "message": f"{ounces} oz = {val:.2f} lbs"}

@register
def unit_metric_tons_to_kg(tons: float) -> dict:
    """Convert metric tons to kilograms."""
    val = float(tons) * 1000.0
    return {"status": "success", "result": val, "message": f"{tons} tons = {val:.2f} kg"}

@register
def unit_kg_to_metric_tons(kg: float) -> dict:
    """Convert kilograms to metric tons."""
    val = float(kg) / 1000.0
    return {"status": "success", "result": val, "message": f"{kg} kg = {val:.4f} tons"}

@register
def unit_stones_to_pounds(stones: float) -> dict:
    """Convert stones to pounds (UK)."""
    val = float(stones) * 14.0
    return {"status": "success", "result": val, "message": f"{stones} st = {val:.2f} lbs"}

@register
def unit_pounds_to_stones(lbs: float) -> dict:
    """Convert pounds to stones."""
    val = float(lbs) / 14.0
    return {"status": "success", "result": val, "message": f"{lbs} lbs = {val:.2f} st"}

@register
def unit_liters_to_gallons(liters: float) -> dict:
    """Convert liters to US gallons."""
    val = float(liters) * 0.264172
    return {"status": "success", "result": val, "message": f"{liters} L = {val:.2f} gal"}

@register
def unit_gallons_to_liters(gallons: float) -> dict:
    """Convert US gallons to liters."""
    val = float(gallons) / 0.264172
    return {"status": "success", "result": val, "message": f"{gallons} gal = {val:.2f} L"}

@register
def unit_milliliters_to_ounces(ml: float) -> dict:
    """Convert milliliters to fluid ounces."""
    val = float(ml) * 0.033814
    return {"status": "success", "result": val, "message": f"{ml} mL = {val:.2f} fl oz"}

@register
def unit_ounces_to_milliliters(fl_oz: float) -> dict:
    """Convert fluid ounces to milliliters."""
    val = float(fl_oz) / 0.033814
    return {"status": "success", "result": val, "message": f"{fl_oz} fl oz = {val:.2f} mL"}

@register
def unit_cups_to_milliliters(cups: float) -> dict:
    """Convert US cups to milliliters."""
    val = float(cups) * 236.588
    return {"status": "success", "result": val, "message": f"{cups} cups = {val:.2f} mL"}

@register
def unit_milliliters_to_cups(ml: float) -> dict:
    """Convert milliliters to US cups."""
    val = float(ml) / 236.588
    return {"status": "success", "result": val, "message": f"{ml} mL = {val:.2f} cups"}

@register
def unit_mph_to_kph(mph: float) -> dict:
    """Convert miles per hour to kilometers per hour."""
    val = float(mph) * 1.60934
    return {"status": "success", "result": val, "message": f"{mph} mph = {val:.2f} km/h"}

@register
def unit_kph_to_mph(kph: float) -> dict:
    """Convert kilometers per hour to miles per hour."""
    val = float(kph) / 1.60934
    return {"status": "success", "result": val, "message": f"{kph} km/h = {val:.2f} mph"}

@register
def unit_meters_per_sec_to_kph(mps: float) -> dict:
    """Convert meters per second to km/h."""
    val = float(mps) * 3.6
    return {"status": "success", "result": val, "message": f"{mps} m/s = {val:.2f} km/h"}

@register
def unit_kph_to_meters_per_sec(kph: float) -> dict:
    """Convert km/h to meters per second."""
    val = float(kph) / 3.6
    return {"status": "success", "result": val, "message": f"{kph} km/h = {val:.2f} m/s"}

@register
def unit_knots_to_kph(knots: float) -> dict:
    """Convert knots to km/h."""
    val = float(knots) * 1.852
    return {"status": "success", "result": val, "message": f"{knots} knots = {val:.2f} km/h"}

@register
def unit_kph_to_knots(kph: float) -> dict:
    """Convert km/h to knots."""
    val = float(kph) / 1.852
    return {"status": "success", "result": val, "message": f"{kph} km/h = {val:.2f} knots"}

@register
def unit_sqft_to_sqmeters(sqft: float) -> dict:
    """Convert square feet to square meters."""
    val = float(sqft) * 0.092903
    return {"status": "success", "result": val, "message": f"{sqft} sq ft = {val:.2f} sq m"}

@register
def unit_sqmeters_to_sqft(sqm: float) -> dict:
    """Convert square meters to square feet."""
    val = float(sqm) / 0.092903
    return {"status": "success", "result": val, "message": f"{sqm} sq m = {val:.2f} sq ft"}

@register
def unit_acres_to_hectares(acres: float) -> dict:
    """Convert acres to hectares."""
    val = float(acres) * 0.404686
    return {"status": "success", "result": val, "message": f"{acres} acres = {val:.2f} ha"}

@register
def unit_hectares_to_acres(ha: float) -> dict:
    """Convert hectares to acres."""
    val = float(ha) / 0.404686
    return {"status": "success", "result": val, "message": f"{ha} ha = {val:.2f} acres"}

@register
def unit_hours_to_seconds(hours: float) -> dict:
    """Convert hours to seconds."""
    val = float(hours) * 3600.0
    return {"status": "success", "result": val, "message": f"{hours} hrs = {val} sec"}

@register
def unit_seconds_to_hours(seconds: float) -> dict:
    """Convert seconds to hours."""
    val = float(seconds) / 3600.0
    return {"status": "success", "result": val, "message": f"{seconds} sec = {val:.4f} hrs"}

@register
def unit_minutes_to_seconds(minutes: float) -> dict:
    """Convert minutes to seconds."""
    val = float(minutes) * 60.0
    return {"status": "success", "result": val, "message": f"{minutes} min = {val} sec"}

@register
def unit_seconds_to_minutes(seconds: float) -> dict:
    """Convert seconds to minutes."""
    val = float(seconds) / 60.0
    return {"status": "success", "result": val, "message": f"{seconds} sec = {val:.2f} min"}

@register
def unit_days_to_hours(days: float) -> dict:
    """Convert days to hours."""
    val = float(days) * 24.0
    return {"status": "success", "result": val, "message": f"{days} days = {val} hrs"}

@register
def unit_hours_to_days(hours: float) -> dict:
    """Convert hours to days."""
    val = float(hours) / 24.0
    return {"status": "success", "result": val, "message": f"{hours} hrs = {val:.2f} days"}

@register
def unit_megabytes_to_gigabytes(mb: float) -> dict:
    """Convert Megabytes (MB) to Gigabytes (GB)."""
    val = float(mb) / 1024.0
    return {"status": "success", "result": val, "message": f"{mb} MB = {val:.4f} GB"}

@register
def unit_gigabytes_to_megabytes(gb: float) -> dict:
    """Convert Gigabytes (GB) to Megabytes (MB)."""
    val = float(gb) * 1024.0
    return {"status": "success", "result": val, "message": f"{gb} GB = {val:.2f} MB"}

@register
def unit_gigabytes_to_terabytes(gb: float) -> dict:
    """Convert Gigabytes (GB) to Terabytes (TB)."""
    val = float(gb) / 1024.0
    return {"status": "success", "result": val, "message": f"{gb} GB = {val:.4f} TB"}

@register
def unit_terabytes_to_gigabytes(tb: float) -> dict:
    """Convert Terabytes (TB) to Gigabytes (GB)."""
    val = float(tb) * 1024.0
    return {"status": "success", "result": val, "message": f"{tb} TB = {val:.2f} GB"}

@register
def unit_bits_to_bytes(bits: int) -> dict:
    """Convert bits to bytes."""
    val = int(bits) / 8.0
    return {"status": "success", "result": val, "message": f"{bits} bits = {val} bytes"}

@register
def unit_bytes_to_bits(b: int) -> dict:
    """Convert bytes to bits."""
    val = int(b) * 8
    return {"status": "success", "result": val, "message": f"{b} bytes = {val} bits"}


# ==========================================
# 2. INDIVIDUAL APP LAUNCHERS (50 Tools)
# ==========================================

def _launch(target: str, name: str) -> dict:
    try:
        os.startfile(target)
        return {"status": "success", "message": f"Launched {name}"}
    except Exception as e:
        try:
            subprocess.Popen(target, shell=True)
            return {"status": "success", "message": f"Launched {name} via shell"}
        except Exception as e2:
            return {"status": "error", "message": f"Failed to launch {name}: {e2}"}

@register
def app_launch_notepad() -> dict:
    """Launch Windows Notepad editor."""
    return _launch("notepad.exe", "Notepad")

@register
def app_launch_calculator() -> dict:
    """Launch Windows Calculator."""
    return _launch("calc.exe", "Calculator")

@register
def app_launch_paint() -> dict:
    """Launch Microsoft Paint."""
    return _launch("mspaint.exe", "Paint")

@register
def app_launch_wordpad() -> dict:
    """Launch Windows WordPad."""
    return _launch("write.exe", "WordPad")

@register
def app_launch_cmd() -> dict:
    """Launch Windows Command Prompt."""
    return _launch("cmd.exe", "Command Prompt")

@register
def app_launch_powershell() -> dict:
    """Launch Windows PowerShell console."""
    return _launch("powershell.exe", "PowerShell")

@register
def app_launch_explorer() -> dict:
    """Launch Windows File Explorer."""
    return _launch("explorer.exe", "File Explorer")

@register
def app_launch_task_manager() -> dict:
    """Launch Windows Task Manager."""
    return _launch("taskmgr.exe", "Task Manager")

@register
def app_launch_control_panel() -> dict:
    """Launch Windows Control Panel."""
    return _launch("control.exe", "Control Panel")

@register
def app_launch_device_manager() -> dict:
    """Launch Windows Device Manager."""
    return _launch("devmgmt.msc", "Device Manager")

@register
def app_launch_disk_management() -> dict:
    """Launch Windows Disk Management."""
    return _launch("diskmgmt.msc", "Disk Management")

@register
def app_launch_event_viewer() -> dict:
    """Launch Windows Event Viewer."""
    return _launch("eventvwr.msc", "Event Viewer")

@register
def app_launch_services() -> dict:
    """Launch Windows Services console."""
    return _launch("services.msc", "Services")

@register
def app_launch_registry_editor() -> dict:
    """Launch Windows Registry Editor (regedit)."""
    return _launch("regedit.exe", "Registry Editor")

@register
def app_launch_system_info() -> dict:
    """Launch Windows System Information (msinfo32)."""
    return _launch("msinfo32.exe", "System Information")

@register
def app_launch_snipping_tool() -> dict:
    """Launch Windows Snipping Tool."""
    return _launch("snippingtool.exe", "Snipping Tool")

@register
def app_launch_character_map() -> dict:
    """Launch Windows Character Map."""
    return _launch("charmap.exe", "Character Map")

@register
def app_launch_magnifier() -> dict:
    """Launch Windows Screen Magnifier."""
    return _launch("magnify.exe", "Magnifier")

@register
def app_launch_on_screen_keyboard() -> dict:
    """Launch Windows On-Screen Keyboard."""
    return _launch("osk.exe", "On-Screen Keyboard")

@register
def app_launch_chrome() -> dict:
    """Launch Google Chrome browser."""
    return _launch("chrome.exe", "Google Chrome")

@register
def app_launch_edge() -> dict:
    """Launch Microsoft Edge browser."""
    return _launch("msedge.exe", "Microsoft Edge")

@register
def app_launch_firefox() -> dict:
    """Launch Mozilla Firefox browser."""
    return _launch("firefox.exe", "Firefox")

@register
def app_launch_brave() -> dict:
    """Launch Brave browser."""
    return _launch("brave.exe", "Brave")

@register
def app_open_youtube() -> dict:
    """Open YouTube in default browser."""
    return _launch("https://www.youtube.com", "YouTube")

@register
def app_open_google() -> dict:
    """Open Google in default browser."""
    return _launch("https://www.google.com", "Google")

@register
def app_open_github() -> dict:
    """Open GitHub in default browser."""
    return _launch("https://www.github.com", "GitHub")

@register
def app_open_gmail() -> dict:
    """Open Gmail in default browser."""
    return _launch("https://mail.google.com", "Gmail")

@register
def app_open_chatgpt() -> dict:
    """Open ChatGPT in default browser."""
    return _launch("https://chatgpt.com", "ChatGPT")

@register
def app_open_wikipedia() -> dict:
    """Open Wikipedia in default browser."""
    return _launch("https://www.wikipedia.org", "Wikipedia")

@register
def app_open_reddit() -> dict:
    """Open Reddit in default browser."""
    return _launch("https://www.reddit.com", "Reddit")

@register
def app_open_twitter() -> dict:
    """Open Twitter/X in default browser."""
    return _launch("https://www.x.com", "X (Twitter)")

@register
def app_open_linkedin() -> dict:
    """Open LinkedIn in default browser."""
    return _launch("https://www.linkedin.com", "LinkedIn")

@register
def app_open_amazon() -> dict:
    """Open Amazon in default browser."""
    return _launch("https://www.amazon.com", "Amazon")

@register
def app_open_google_maps() -> dict:
    """Open Google Maps in default browser."""
    return _launch("https://maps.google.com", "Google Maps")

@register
def app_launch_vscode() -> dict:
    """Launch Visual Studio Code."""
    return _launch("code", "Visual Studio Code")

@register
def app_launch_spotify() -> dict:
    """Launch Spotify Desktop."""
    return _launch("spotify.exe", "Spotify")

@register
def app_launch_vlc() -> dict:
    """Launch VLC Media Player."""
    return _launch("vlc.exe", "VLC Player")

@register
def app_launch_discord() -> dict:
    """Launch Discord Desktop."""
    return _launch("discord.exe", "Discord")

@register
def app_launch_telegram_desktop() -> dict:
    """Launch Telegram Desktop."""
    return _launch("telegram.exe", "Telegram Desktop")

@register
def app_launch_steam() -> dict:
    """Launch Steam Client."""
    return _launch("steam.exe", "Steam")

@register
def app_launch_word() -> dict:
    """Launch Microsoft Word."""
    return _launch("winword.exe", "Microsoft Word")

@register
def app_launch_excel() -> dict:
    """Launch Microsoft Excel."""
    return _launch("excel.exe", "Microsoft Excel")

@register
def app_launch_powerpoint() -> dict:
    """Launch Microsoft PowerPoint."""
    return _launch("powerpnt.exe", "Microsoft PowerPoint")


# ==========================================
# 3. MEDIA & AUDIO CONTROLS (20 Tools)
# ==========================================

@register
def media_play_pause() -> dict:
    """Toggle Play / Pause for media playback."""
    pyautogui.press("playpause")
    return {"status": "success", "message": "Triggered media Play/Pause"}

@register
def media_next_track() -> dict:
    """Skip to next media track."""
    pyautogui.press("nexttrack")
    return {"status": "success", "message": "Triggered next media track"}

@register
def media_prev_track() -> dict:
    """Skip to previous media track."""
    pyautogui.press("prevtrack")
    return {"status": "success", "message": "Triggered previous media track"}

@register
def media_stop() -> dict:
    """Stop media playback."""
    pyautogui.press("stop")
    return {"status": "success", "message": "Triggered media stop"}

@register
def media_volume_mute_toggle() -> dict:
    """Toggle master audio mute."""
    pyautogui.press("volumemute")
    return {"status": "success", "message": "Toggled volume mute"}

@register
def media_volume_up_5() -> dict:
    """Increase volume by 5 steps."""
    for _ in range(5):
        pyautogui.press("volumeup")
    return {"status": "success", "message": "Volume increased +5"}

@register
def media_volume_up_10() -> dict:
    """Increase volume by 10 steps."""
    for _ in range(10):
        pyautogui.press("volumeup")
    return {"status": "success", "message": "Volume increased +10"}

@register
def media_volume_down_5() -> dict:
    """Decrease volume by 5 steps."""
    for _ in range(5):
        pyautogui.press("volumedown")
    return {"status": "success", "message": "Volume decreased -5"}

@register
def media_volume_down_10() -> dict:
    """Decrease volume by 10 steps."""
    for _ in range(10):
        pyautogui.press("volumedown")
    return {"status": "success", "message": "Volume decreased -10"}

@register
def sound_beep_default() -> dict:
    """Play default Windows alert beep sound."""
    ctypes.windll.user32.MessageBeep(0)
    return {"status": "success", "message": "Played default beep"}


# ==========================================
# 4. KEYBOARD FUNCTION KEYS & SHORTCUTS (30 Tools)
# ==========================================

for _f in range(1, 13):
    _key = f"f{_f}"
    def _make_f_func(k):
        def _f_handler():
            pyautogui.press(k)
            return {"status": "success", "message": f"Pressed {k.upper()}"}
        _f_handler.__name__ = f"key_press_{k}"
        _f_handler.__doc__ = f"Press keyboard function key {k.upper()}."
        return _f_handler
    register(_make_f_func(_key))

@register
def hotkey_copy() -> dict:
    """Execute Ctrl+C (Copy)."""
    pyautogui.hotkey("ctrl", "c")
    return {"status": "success", "message": "Executed Ctrl+C"}

@register
def hotkey_paste() -> dict:
    """Execute Ctrl+V (Paste)."""
    pyautogui.hotkey("ctrl", "v")
    return {"status": "success", "message": "Executed Ctrl+V"}

@register
def hotkey_cut() -> dict:
    """Execute Ctrl+X (Cut)."""
    pyautogui.hotkey("ctrl", "x")
    return {"status": "success", "message": "Executed Ctrl+X"}

@register
def hotkey_select_all() -> dict:
    """Execute Ctrl+A (Select All)."""
    pyautogui.hotkey("ctrl", "a")
    return {"status": "success", "message": "Executed Ctrl+A"}

@register
def hotkey_undo() -> dict:
    """Execute Ctrl+Z (Undo)."""
    pyautogui.hotkey("ctrl", "z")
    return {"status": "success", "message": "Executed Ctrl+Z"}

@register
def hotkey_redo() -> dict:
    """Execute Ctrl+Y (Redo)."""
    pyautogui.hotkey("ctrl", "y")
    return {"status": "success", "message": "Executed Ctrl+Y"}

@register
def hotkey_save() -> dict:
    """Execute Ctrl+S (Save)."""
    pyautogui.hotkey("ctrl", "s")
    return {"status": "success", "message": "Executed Ctrl+S"}

@register
def hotkey_find() -> dict:
    """Execute Ctrl+F (Find)."""
    pyautogui.hotkey("ctrl", "f")
    return {"status": "success", "message": "Executed Ctrl+F"}

@register
def hotkey_close_tab() -> dict:
    """Execute Ctrl+W (Close active tab)."""
    pyautogui.hotkey("ctrl", "w")
    return {"status": "success", "message": "Executed Ctrl+W"}

@register
def hotkey_new_tab() -> dict:
    """Execute Ctrl+T (New tab)."""
    pyautogui.hotkey("ctrl", "t")
    return {"status": "success", "message": "Executed Ctrl+T"}

@register
def hotkey_reopen_tab() -> dict:
    """Execute Ctrl+Shift+T (Reopen last closed tab)."""
    pyautogui.hotkey("ctrl", "shift", "t")
    return {"status": "success", "message": "Executed Ctrl+Shift+T"}

@register
def hotkey_switch_app() -> dict:
    """Execute Alt+Tab (Switch application window)."""
    pyautogui.hotkey("alt", "tab")
    return {"status": "success", "message": "Executed Alt+Tab"}

@register
def hotkey_show_desktop() -> dict:
    """Execute Win+D (Show/Hide Desktop)."""
    pyautogui.hotkey("win", "d")
    return {"status": "success", "message": "Executed Win+D"}

@register
def hotkey_open_run() -> dict:
    """Execute Win+R (Open Run Dialog)."""
    pyautogui.hotkey("win", "r")
    return {"status": "success", "message": "Executed Win+R"}

@register
def hotkey_open_file_explorer() -> dict:
    """Execute Win+E (Open File Explorer)."""
    pyautogui.hotkey("win", "e")
    return {"status": "success", "message": "Executed Win+E"}

@register
def hotkey_lock_pc() -> dict:
    """Execute Win+L (Lock Windows Workstation)."""
    pyautogui.hotkey("win", "l")
    return {"status": "success", "message": "Executed Win+L"}


# ==========================================
# 5. WINDOWS SETTINGS & URI SCHEMES (30 Tools)
# ==========================================

_settings_map = {
    "display": ("ms-settings:display", "Display settings"),
    "sound": ("ms-settings:sound", "Sound settings"),
    "notifications": ("ms-settings:notifications", "Notification settings"),
    "power": ("ms-settings:powersleep", "Power & Sleep settings"),
    "battery": ("ms-settings:batterysaver", "Battery settings"),
    "storage": ("ms-settings:storagesense", "Storage settings"),
    "multitasking": ("ms-settings:multitasking", "Multitasking settings"),
    "bluetooth": ("ms-settings:bluetooth", "Bluetooth settings"),
    "printers": ("ms-settings:printers", "Printers & Scanners"),
    "mouse": ("ms-settings:mousetouchpad", "Mouse settings"),
    "typing": ("ms-settings:typing", "Typing settings"),
    "network_status": ("ms-settings:network-status", "Network Status"),
    "wifi": ("ms-settings:network-wifi", "Wi-Fi settings"),
    "ethernet": ("ms-settings:network-ethernet", "Ethernet settings"),
    "vpn": ("ms-settings:network-vpn", "VPN settings"),
    "personalization": ("ms-settings:personalization", "Personalization"),
    "background": ("ms-settings:personalization-background", "Desktop Background"),
    "colors": ("ms-settings:personalization-colors", "Color & Theme settings"),
    "lockscreen": ("ms-settings:lockscreen", "Lock Screen settings"),
    "themes": ("ms-settings:themes", "Themes settings"),
    "apps": ("ms-settings:appsfeatures", "Apps & Features"),
    "default_apps": ("ms-settings:defaultapps", "Default Apps"),
    "startup_apps": ("ms-settings:startupapps", "Startup Apps"),
    "date_time": ("ms-settings:dateandtime", "Date & Time settings"),
    "region_language": ("ms-settings:regionlanguage", "Region & Language"),
    "windows_update": ("ms-settings:windowsupdate", "Windows Update"),
    "windows_security": ("ms-settings:windowsdefender", "Windows Security"),
    "recovery": ("ms-settings:recovery", "System Recovery settings")
}

for _s_name, (_uri, _desc) in _settings_map.items():
    def _make_settings_func(u, d, n):
        def _h():
            os.startfile(u)
            return {"status": "success", "message": f"Opened {d}"}
        _h.__name__ = f"settings_open_{n}"
        _h.__doc__ = f"Open Windows {d} ({u})."
        return _h
    register(_make_settings_func(_uri, _desc, _s_name))


# ==========================================
# 6. GEOMETRY & SHAPES (20 Tools)
# ==========================================

@register
def geo_circle_area(radius: float) -> dict:
    """Calculate area of a circle given radius."""
    r = float(radius)
    area = math.pi * (r ** 2)
    return {"status": "success", "area": area, "message": f"Area: {area:.4f}"}

@register
def geo_circle_circumference(radius: float) -> dict:
    """Calculate circumference of a circle given radius."""
    r = float(radius)
    c = 2 * math.pi * r
    return {"status": "success", "circumference": c, "message": f"Circumference: {c:.4f}"}

@register
def geo_rectangle_area(width: float, height: float) -> dict:
    """Calculate area of rectangle (w * h)."""
    area = float(width) * float(height)
    return {"status": "success", "area": area, "message": f"Area: {area:.4f}"}

@register
def geo_rectangle_perimeter(width: float, height: float) -> dict:
    """Calculate perimeter of rectangle 2*(w + h)."""
    p = 2 * (float(width) + float(height))
    return {"status": "success", "perimeter": p, "message": f"Perimeter: {p:.4f}"}

@register
def geo_triangle_area(base: float, height: float) -> dict:
    """Calculate area of triangle (0.5 * base * height)."""
    area = 0.5 * float(base) * float(height)
    return {"status": "success", "area": area, "message": f"Area: {area:.4f}"}

@register
def geo_sphere_volume(radius: float) -> dict:
    """Calculate volume of a sphere given radius."""
    r = float(radius)
    vol = (4/3) * math.pi * (r ** 3)
    return {"status": "success", "volume": vol, "message": f"Volume: {vol:.4f}"}

@register
def geo_cylinder_volume(radius: float, height: float) -> dict:
    """Calculate volume of a cylinder given radius and height."""
    r = float(radius)
    h = float(height)
    vol = math.pi * (r ** 2) * h
    return {"status": "success", "volume": vol, "message": f"Volume: {vol:.4f}"}

@register
def geo_cone_volume(radius: float, height: float) -> dict:
    """Calculate volume of a cone given radius and height."""
    r = float(radius)
    h = float(height)
    vol = (1/3) * math.pi * (r ** 2) * h
    return {"status": "success", "volume": vol, "message": f"Volume: {vol:.4f}"}

@register
def geo_hypotenuse(a: float, b: float) -> dict:
    """Calculate right-triangle hypotenuse sqrt(a^2 + b^2)."""
    h = math.hypot(float(a), float(b))
    return {"status": "success", "hypotenuse": h, "message": f"Hypotenuse: {h:.4f}"}

@register
def geo_distance_2d(x1: float, y1: float, x2: float, y2: float) -> dict:
    """Calculate Euclidean distance between points (x1, y1) and (x2, y2)."""
    d = math.hypot(float(x2) - float(x1), float(y2) - float(y1))
    return {"status": "success", "distance": d, "message": f"Distance: {d:.4f}"}


# ==========================================
# 7. RANDOM GENERATORS (20 Tools)
# ==========================================

@register
def random_int(min_val: int = 1, max_val: int = 100) -> dict:
    """Generate a random integer between min_val and max_val inclusive."""
    val = random.randint(int(min_val), int(max_val))
    return {"status": "success", "number": val, "message": str(val)}

@register
def random_float_val(min_val: float = 0.0, max_val: float = 1.0) -> dict:
    """Generate a random floating point number between min_val and max_val."""
    val = random.uniform(float(min_val), float(max_val))
    return {"status": "success", "number": val, "message": f"{val:.4f}"}

@register
def random_roll_dice(sides: int = 6) -> dict:
    """Roll a die with given number of sides (default 6)."""
    val = random.randint(1, int(sides))
    return {"status": "success", "roll": val, "message": f"Rolled {val} on d{sides}"}

@register
def random_flip_coin() -> dict:
    """Flip a coin (Heads or Tails)."""
    res = random.choice(["Heads", "Tails"])
    return {"status": "success", "result": res, "message": f"Coin flip: {res}"}

@register
def random_color_hex() -> dict:
    """Generate a random hex color code (e.g. #3A7BD5)."""
    color = f"#{random.randint(0, 0xFFFFFF):06X}"
    return {"status": "success", "color": color, "message": color}

@register
def random_ipv4() -> dict:
    """Generate a random IPv4 address string."""
    ip = ".".join(str(random.randint(1, 254)) for _ in range(4))
    return {"status": "success", "ip": ip, "message": ip}

@register
def random_mac_address() -> dict:
    """Generate a random MAC address string."""
    mac = ":".join(f"{random.randint(0, 255):02x}" for _ in range(6))
    return {"status": "success", "mac": mac, "message": mac}


# ==========================================
# 8. DIRECTORY & FILE UTILITIES (30 Tools)
# ==========================================

@register
def path_get_desktop() -> dict:
    """Get absolute path to user's Desktop directory."""
    p = str(Path.home() / "Desktop")
    return {"status": "success", "path": p, "message": p}

@register
def path_get_documents() -> dict:
    """Get absolute path to user's Documents directory."""
    p = str(Path.home() / "Documents")
    return {"status": "success", "path": p, "message": p}

@register
def path_get_downloads() -> dict:
    """Get absolute path to user's Downloads directory."""
    p = str(Path.home() / "Downloads")
    return {"status": "success", "path": p, "message": p}

@register
def path_get_pictures() -> dict:
    """Get absolute path to user's Pictures directory."""
    p = str(Path.home() / "Pictures")
    return {"status": "success", "path": p, "message": p}

@register
def path_get_temp() -> dict:
    """Get absolute path to system Temp directory."""
    p = os.environ.get("TEMP", "C:\\Windows\\Temp")
    return {"status": "success", "path": p, "message": p}

@register
def path_get_home() -> dict:
    """Get user's home directory path."""
    p = str(Path.home())
    return {"status": "success", "path": p, "message": p}

@register
def file_check_exists(file_path: str) -> dict:
    """Check if file or folder exists at path."""
    p = Path(file_path)
    exists = p.exists()
    return {"status": "success", "exists": exists, "message": f"{file_path} {'EXISTS' if exists else 'DOES NOT EXIST'}"}

@register
def file_get_size_bytes(file_path: str) -> dict:
    """Get size of a file in bytes."""
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        return {"status": "error", "message": f"File not found: {file_path}"}
    size = p.stat().st_size
    return {"status": "success", "bytes": size, "message": f"{size} bytes"}

@register
def file_delete_safe(file_path: str) -> dict:
    """Delete a file permanently."""
    p = Path(file_path)
    if not p.exists():
        return {"status": "error", "message": f"File does not exist: {file_path}"}
    p.unlink()
    return {"status": "success", "message": f"Deleted {file_path}"}

@register
def file_create_empty(file_path: str) -> dict:
    """Create an empty file at path."""
    p = Path(file_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.touch()
    return {"status": "success", "message": f"Created empty file at {file_path}"}

@register
def dir_create_directory(dir_path: str) -> dict:
    """Create a new folder/directory."""
    p = Path(dir_path)
    p.mkdir(parents=True, exist_ok=True)
    return {"status": "success", "message": f"Created folder {dir_path}"}


# ==========================================
# 9. WINDOWS COMMANDS & WMI/CIM TELEMETRY (40 Tools)
# ==========================================

def _run_ps_json(cmd: str):
    full_cmd = f"{cmd} | ConvertTo-Json -Depth 2"
    r = subprocess.run(["powershell", "-NoProfile", "-Command", full_cmd], capture_output=True, text=True)
    import json
    try:
        data = json.loads(r.stdout)
        return {"status": "success", "data": data, "message": str(data)[:200]}
    except Exception:
        return {"status": "success", "raw": r.stdout.strip(), "message": r.stdout[:200]}

@register
def sys_get_cpu_specs() -> dict:
    """Get detailed CPU manufacturer, cores, threads, clock speed."""
    return _run_ps_json("Get-CimInstance Win32_Processor | Select-Object Name, NumberOfCores, NumberOfLogicalProcessors, MaxClockSpeed")

@register
def sys_get_installed_ram_modules() -> dict:
    """Get detailed physical RAM sticks (capacity, speed, manufacturer)."""
    return _run_ps_json("Get-CimInstance Win32_PhysicalMemory | Select-Object Capacity, Speed, Manufacturer, PartNumber")

@register
def sys_get_logical_disks() -> dict:
    """Get all disk drive partitions, file systems, free space."""
    return _run_ps_json("Get-CimInstance Win32_LogicalDisk | Select-Object DeviceID, VolumeName, FileSystem, Size, FreeSpace")

@register
def sys_get_physical_disks() -> dict:
    """Get physical hard drives and SSD models."""
    return _run_ps_json("Get-CimInstance Win32_DiskDrive | Select-Object Model, InterfaceType, Size, Status")

@register
def sys_get_network_adapters_specs() -> dict:
    """Get hardware network adapter specifications."""
    return _run_ps_json("Get-CimInstance Win32_NetworkAdapter | Where-Object { $_.PhysicalAdapter -eq $true } | Select-Object Name, Manufacturer, MACAddress, Speed")

@register
def sys_get_sound_devices() -> dict:
    """List audio and sound output devices."""
    return _run_ps_json("Get-CimInstance Win32_SoundDevice | Select-Object Name, Manufacturer, Status")

@register
def sys_get_usb_controllers() -> dict:
    """List motherboard USB host controllers."""
    return _run_ps_json("Get-CimInstance Win32_USBController | Select-Object Name, Manufacturer")

@register
def sys_get_printers() -> dict:
    """List installed local and network printers."""
    return _run_ps_json("Get-CimInstance Win32_Printer | Select-Object Name, Default, PortName, DriverName")

@register
def sys_get_installed_hotfixes() -> dict:
    """List recent Windows Updates and security hotfixes."""
    return _run_ps_json("Get-CimInstance Win32_QuickFixEngineering | Select-Object -First 10 HotFixID, Description, InstalledOn")

@register
def sys_get_startup_programs() -> dict:
    """List applications registered to run at Windows startup."""
    return _run_ps_json("Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location, User")

@register
def sys_get_system_drivers(limit: int = 15) -> dict:
    """List installed Windows system device drivers."""
    return _run_ps_json(f"Get-CimInstance Win32_SystemDriver | Select-Object -First {int(limit)} Name, DisplayName, State, StartMode")

@register
def sys_get_logged_in_users() -> dict:
    """List active user sessions on this machine."""
    return _run_ps_json("Get-CimInstance Win32_LoggedOnUser | Select-Object -First 5 Antecedent, Dependent")

@register
def sys_get_time_zone_details() -> dict:
    """Get Windows system timezone details and daylight savings status."""
    return _run_ps_json("Get-CimInstance Win32_TimeZone | Select-Object Caption, Bias, DaylightName, StandardName")

@register
def sys_get_pagefile_settings() -> dict:
    """Get Windows virtual memory pagefile sizes and configuration."""
    return _run_ps_json("Get-CimInstance Win32_PageFileSetting | Select-Object Name, InitialSize, MaximumSize")

@register
def sys_get_battery_status_full() -> dict:
    """Get battery charge, chemistry, and estimated remaining run time."""
    return _run_ps_json("Get-CimInstance Win32_Battery | Select-Object Name, EstimatedChargeRemaining, BatteryStatus, Chemistry")

@register
def sys_get_recent_system_errors() -> dict:
    """Query recent Windows Event Viewer System Error logs."""
    return _run_ps_json("Get-EventLog -LogName System -EntryType Error -Newest 5 | Select-Object EventID, Source, TimeGenerated, Message")

@register
def sys_get_network_shares() -> dict:
    """List shared network folders on this computer."""
    return _run_ps_json("Get-CimInstance Win32_Share | Select-Object Name, Path, Description")

@register
def sys_get_firewall_profiles() -> dict:
    """Get Windows Firewall profile status (Domain, Private, Public)."""
    return _run_ps_json("Get-NetFirewallProfile | Select-Object Name, Enabled")


# ==========================================
# 10. TEXT & STRING PROCESSING FILTERS (35 Tools)
# ==========================================

@register
def str_to_binary(text: str) -> dict:
    """Convert string to binary representation (8-bit bytes)."""
    b = " ".join(format(ord(c), "08b") for c in text)
    return {"status": "success", "binary": b, "message": b}

@register
def str_from_binary(binary_string: str) -> dict:
    """Convert binary string back to human readable text."""
    try:
        parts = binary_string.strip().split()
        chars = [chr(int(p, 2)) for p in parts]
        res = "".join(chars)
        return {"status": "success", "text": res, "message": res}
    except Exception as e:
        return {"status": "error", "message": f"Binary decode error: {e}"}

@register
def str_to_hex(text: str) -> dict:
    """Convert text to hexadecimal string."""
    h = text.encode("utf-8").hex()
    return {"status": "success", "hex": h, "message": h}

@register
def str_from_hex(hex_string: str) -> dict:
    """Convert hexadecimal string back to text."""
    try:
        res = bytes.fromhex(hex_string.strip()).decode("utf-8")
        return {"status": "success", "text": res, "message": res}
    except Exception as e:
        return {"status": "error", "message": f"Hex decode error: {e}"}

@register
def str_rot13(text: str) -> dict:
    """Apply ROT13 cipher to text."""
    import codecs
    res = codecs.encode(text, "rot_13")
    return {"status": "success", "rot13": res, "message": res}

@register
def str_to_morse(text: str) -> dict:
    """Convert alphanumeric text to Morse code."""
    morse_map = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 'F': '..-.',
        'G': '--.', 'H': '....', 'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
        'M': '--', 'N': '-.', 'O': '---', 'P': '.--.', 'Q': '--.-', 'R': '.-.',
        'S': '...', 'T': '-', 'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-',
        'Y': '-.--', 'Z': '--..', '1': '.----', '2': '..---', '3': '...--',
        '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
        '9': '----.', '0': '-----', ' ': '/'
    }
    encoded = " ".join(morse_map.get(c.upper(), c) for c in text)
    return {"status": "success", "morse": encoded, "message": encoded}

@register
def str_to_camel_case(text: str) -> dict:
    """Convert string to camelCase."""
    import re
    s = re.sub(r"(_|-)+", " ", text).title().replace(" ", "")
    res = s[0].lower() + s[1:] if s else ""
    return {"status": "success", "camelCase": res, "message": res}

@register
def str_to_snake_case(text: str) -> dict:
    """Convert string to snake_case."""
    import re
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r'\1_\2', text)
    s = re.sub(r"([a-z\d])([A-Z])", r'\1_\2', s)
    s = re.sub(r"[-\s]+", "_", s)
    res = s.lower()
    return {"status": "success", "snake_case": res, "message": res}

@register
def str_to_kebab_case(text: str) -> dict:
    """Convert string to kebab-case."""
    import re
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r'\1-\2', text)
    s = re.sub(r"([a-z\d])([A-Z])", r'\1-\2', s)
    s = re.sub(r"[_\s]+", "-", s)
    res = s.lower()
    return {"status": "success", "kebab_case": res, "message": res}

@register
def str_is_palindrome(text: str) -> dict:
    """Check if string is a palindrome ignoring case and spaces."""
    import re
    clean = re.sub(r"[^a-zA-Z0-9]", "", text).lower()
    is_pal = (clean == clean[::-1])
    return {"status": "success", "is_palindrome": is_pal, "message": f"{'YES' if is_pal else 'NO'}, '{text}' is {'a' if is_pal else 'not a'} palindrome"}

@register
def str_count_vowels_consonants(text: str) -> dict:
    """Count vowels, consonants, and digits in text."""
    vowels = set("aeiouAEIOU")
    v_count = sum(1 for c in text if c in vowels)
    c_count = sum(1 for c in text if c.isalpha() and c not in vowels)
    d_count = sum(1 for c in text if c.isdigit())
    return {"status": "success", "vowels": v_count, "consonants": c_count, "digits": d_count, "message": f"{v_count} vowels, {c_count} consonants, {d_count} digits"}

@register
def str_extract_emails(text: str) -> dict:
    """Extract all email addresses from text."""
    import re
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    return {"status": "success", "emails": emails, "count": len(emails), "message": f"Found {len(emails)} email(s)"}

@register
def str_extract_urls(text: str) -> dict:
    """Extract all web URLs from text."""
    import re
    urls = re.findall(r"https?://[^\s<>\"']+", text)
    return {"status": "success", "urls": urls, "count": len(urls), "message": f"Found {len(urls)} URL(s)"}

@register
def str_extract_numbers(text: str) -> dict:
    """Extract all numbers (integers and floats) from text."""
    import re
    nums = [float(x) if '.' in x else int(x) for x in re.findall(r"[-+]?\d*\.?\d+", text) if x and x != '-']
    return {"status": "success", "numbers": nums, "count": len(nums), "message": f"Found {len(nums)} number(s)"}

@register
def str_slugify(text: str) -> dict:
    """Convert string to a clean URL slug."""
    import re
    s = text.lower().strip()
    s = re.sub(r"[^\w\s-]", "", s)
    s = re.sub(r"[-\s]+", "-", s)
    return {"status": "success", "slug": s, "message": s}


# ==========================================
# 11. SPECIALIZED NUMBER THEORY & MATH (25 Tools)
# ==========================================

@register
def math_is_prime(n: int) -> dict:
    """Test whether integer n is a prime number."""
    val = int(n)
    if val <= 1:
        return {"status": "success", "is_prime": False, "message": f"{val} is not prime"}
    if val <= 3:
        return {"status": "success", "is_prime": True, "message": f"{val} is prime"}
    if val % 2 == 0 or val % 3 == 0:
        return {"status": "success", "is_prime": False, "message": f"{val} is not prime"}
    i = 5
    while i * i <= val:
        if val % i == 0 or val % (i + 2) == 0:
            return {"status": "success", "is_prime": False, "message": f"{val} is not prime"}
        i += 6
    return {"status": "success", "is_prime": True, "message": f"{val} is prime"}

@register
def math_prime_factors(n: int) -> dict:
    """Find all prime factors of integer n."""
    val = int(n)
    factors = []
    d = 2
    while d * d <= val:
        while val % d == 0:
            factors.append(d)
            val //= d
        d += 1
    if val > 1:
        factors.append(val)
    return {"status": "success", "factors": factors, "message": f"Prime factors: {factors}"}

@register
def math_is_even(n: int) -> dict:
    """Check if number is even."""
    res = (int(n) % 2 == 0)
    return {"status": "success", "is_even": res, "message": f"{n} is {'EVEN' if res else 'ODD'}"}

@register
def math_is_odd(n: int) -> dict:
    """Check if number is odd."""
    res = (int(n) % 2 != 0)
    return {"status": "success", "is_odd": res, "message": f"{n} is {'ODD' if res else 'EVEN'}"}

@register
def math_is_power_of_two(n: int) -> dict:
    """Check if number is a power of 2."""
    val = int(n)
    res = (val > 0) and ((val & (val - 1)) == 0)
    return {"status": "success", "is_power_of_two": res, "message": f"{n} {'is' if res else 'is not'} a power of 2"}

@register
def math_fibonacci_n(n: int) -> dict:
    """Get the n-th Fibonacci number."""
    val = int(n)
    if val < 0 or val > 100:
        return {"status": "error", "message": "n must be 0 to 100"}
    a, b = 0, 1
    for _ in range(val):
        a, b = b, a + b
    return {"status": "success", "n": val, "fibonacci": a, "message": f"Fibonacci({val}) = {a}"}

@register
def math_sum_of_digits(n: int) -> dict:
    """Calculate the sum of all digits in an integer."""
    s = sum(int(c) for c in str(abs(int(n))))
    return {"status": "success", "sum": s, "message": f"Sum of digits: {s}"}

@register
def math_is_perfect_square(n: int) -> dict:
    """Check if integer is a perfect square."""
    val = int(n)
    if val < 0:
        return {"status": "success", "is_perfect_square": False, "message": "Negative numbers cannot be squares"}
    root = math.isqrt(val)
    res = (root * root == val)
    return {"status": "success", "is_perfect_square": res, "square_root": root if res else None, "message": f"{n} {'IS' if res else 'IS NOT'} a square"}

@register
def math_clamp(val: float, min_val: float, max_val: float) -> dict:
    """Clamp a value between min and max bounds."""
    res = max(float(min_val), min(float(val), float(max_val)))
    return {"status": "success", "result": res, "message": str(res)}


# ==========================================
# 12. SPECIALIZED ONLINE QUERIES & FEEDS (20 Tools)
# ==========================================

@register
def online_get_crypto_price(coin: str = "bitcoin") -> dict:
    """Get current USD price and 24h change for a cryptocurrency via CoinGecko."""
    import requests
    try:
        r = requests.get(f"https://api.coingecko.com/api/v3/simple/price?ids={coin.lower()}&vs_currencies=usd&include_24hr_change=true", timeout=6)
        data = r.json().get(coin.lower(), {})
        price = data.get("usd")
        change = data.get("usd_24h_change")
        return {"status": "success", "coin": coin, "price_usd": price, "change_24h": round(change, 2) if change else None, "message": f"{coin.upper()}: ${price} ({round(change, 2) if change else 0}%)"}
    except Exception as e:
        return {"status": "error", "message": f"Could not fetch crypto price: {e}"}

@register
def online_get_stock_quote(symbol: str = "AAPL") -> dict:
    """Fetch latest stock market quote via DuckDuckGo financial query."""
    from tools.search_tools import web_search
    return web_search(f"{symbol} stock price today quote", max_results=2)

@register
def online_get_weather_city(city: str = "London") -> dict:
    """Get instant weather forecast for a city via wttr.in."""
    import requests
    try:
        r = requests.get(f"https://wttr.in/{city}?format=%C+%t+%w+%h", timeout=6)
        return {"status": "success", "city": city, "weather": r.text.strip(), "message": f"{city}: {r.text.strip()}"}
    except Exception as e:
        return {"status": "error", "message": f"Weather lookup failed: {e}"}

@register
def online_wikipedia_summary(topic: str) -> dict:
    """Get instant summary paragraph from Wikipedia for a topic."""
    import requests
    try:
        r = requests.get(f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(topic)}", timeout=6)
        if r.status_code == 200:
            data = r.json()
            return {"status": "success", "title": data.get("title"), "extract": data.get("extract"), "url": data.get("content_urls", {}).get("desktop", {}).get("page"), "message": data.get("extract")[:300]}
        return {"status": "error", "message": f"No Wikipedia entry for '{topic}'"}
    except Exception as e:
        return {"status": "error", "message": f"Wikipedia query error: {e}"}


# ==========================================
# 13. EXTENDED FILE & DISK OPERATIONS (20 Tools)
# ==========================================

@register
def file_count_lines(file_path: str) -> dict:
    """Count total number of lines in a file."""
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        return {"status": "error", "message": "File not found"}
    count = sum(1 for _ in open(p, "r", encoding="utf-8", errors="ignore"))
    return {"status": "success", "lines": count, "message": f"{count} lines"}

@register
def file_read_head(file_path: str, lines_count: int = 10) -> dict:
    """Read first N lines of a file (head)."""
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        return {"status": "error", "message": "File not found"}
    lines = []
    with open(p, "r", encoding="utf-8", errors="ignore") as f:
        for _ in range(int(lines_count)):
            line = f.readline()
            if not line:
                break
            lines.append(line)
    return {"status": "success", "lines": lines, "content": "".join(lines), "message": f"Read {len(lines)} lines"}

@register
def file_read_tail(file_path: str, lines_count: int = 10) -> dict:
    """Read last N lines of a file (tail)."""
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        return {"status": "error", "message": "File not found"}
    all_lines = open(p, "r", encoding="utf-8", errors="ignore").readlines()
    tail = all_lines[-int(lines_count):]
    return {"status": "success", "lines": tail, "content": "".join(tail), "message": f"Read last {len(tail)} lines"}

@register
def file_get_checksum_sha256(file_path: str) -> dict:
    """Calculate SHA-256 checksum hash of a local file."""
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        return {"status": "error", "message": "File not found"}
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    digest = h.hexdigest()
    return {"status": "success", "sha256": digest, "message": digest}

@register
def file_get_checksum_md5(file_path: str) -> dict:
    """Calculate MD5 checksum hash of a local file."""
    p = Path(file_path)
    if not p.exists() or not p.is_file():
        return {"status": "error", "message": "File not found"}
    h = hashlib.md5()
    with open(p, "rb") as f:
        while chunk := f.read(8192):
            h.update(chunk)
    digest = h.hexdigest()
    return {"status": "success", "md5": digest, "message": digest}

@register
def file_copy_to(src_path: str, dst_path: str) -> dict:
    """Copy a file from src to dst."""
    try:
        shutil.copy2(src_path, dst_path)
        return {"status": "success", "message": f"Copied {src_path} -> {dst_path}"}
    except Exception as e:
        return {"status": "error", "message": f"Copy failed: {e}"}

@register
def file_move_to(src_path: str, dst_path: str) -> dict:
    """Move or rename a file from src to dst."""
    try:
        shutil.move(src_path, dst_path)
        return {"status": "success", "message": f"Moved {src_path} -> {dst_path}"}
    except Exception as e:
        return {"status": "error", "message": f"Move failed: {e}"}

@register
def dir_get_file_count(dir_path: str) -> dict:
    """Count files and folders in directory."""
    p = Path(dir_path)
    if not p.exists() or not p.is_dir():
        return {"status": "error", "message": "Directory not found"}
    files = sum(1 for x in p.iterdir() if x.is_file())
    dirs = sum(1 for x in p.iterdir() if x.is_dir())
    return {"status": "success", "files": files, "folders": dirs, "message": f"{files} files, {dirs} folders"}


# ==========================================
# 14. WINDOWS CONTROL PANEL APPLETS (15 Tools)
# ==========================================

def _run_cpl(applet: str, name: str) -> dict:
    try:
        subprocess.Popen(f"control.exe {applet}", shell=True)
        return {"status": "success", "message": f"Opened {name} ({applet})"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to open {name}: {e}"}

@register
def cpl_open_programs_and_features() -> dict:
    """Open Windows Programs and Features (appwiz.cpl)."""
    return _run_cpl("appwiz.cpl", "Programs and Features")

@register
def cpl_open_network_connections() -> dict:
    """Open Windows Network Connections (ncpa.cpl)."""
    return _run_cpl("ncpa.cpl", "Network Connections")

@register
def cpl_open_power_options() -> dict:
    """Open Windows Power Options (powercfg.cpl)."""
    return _run_cpl("powercfg.cpl", "Power Options")

@register
def cpl_open_sound_settings() -> dict:
    """Open Windows Sound Properties (mmsys.cpl)."""
    return _run_cpl("mmsys.cpl", "Sound Properties")

@register
def cpl_open_display_properties() -> dict:
    """Open Windows Display Properties (desk.cpl)."""
    return _run_cpl("desk.cpl", "Display Properties")

@register
def cpl_open_date_time() -> dict:
    """Open Windows Date and Time (timedate.cpl)."""
    return _run_cpl("timedate.cpl", "Date and Time")

@register
def cpl_open_mouse_properties() -> dict:
    """Open Windows Mouse Properties (main.cpl)."""
    return _run_cpl("main.cpl", "Mouse Properties")

@register
def cpl_open_firewall() -> dict:
    """Open Windows Defender Firewall (firewall.cpl)."""
    return _run_cpl("firewall.cpl", "Windows Firewall")

@register
def cpl_open_internet_options() -> dict:
    """Open Windows Internet Properties (inetcpl.cpl)."""
    return _run_cpl("inetcpl.cpl", "Internet Options")

@register
def cpl_open_region_settings() -> dict:
    """Open Windows Region & Formatting (intl.cpl)."""
    return _run_cpl("intl.cpl", "Region Settings")

@register
def cpl_open_game_controllers() -> dict:
    """Open Windows Game Controllers (joy.cpl)."""
    return _run_cpl("joy.cpl", "Game Controllers")

@register
def cpl_open_phone_and_modem() -> dict:
    """Open Windows Phone and Modem (telephon.cpl)."""
    return _run_cpl("telephon.cpl", "Phone and Modem")

@register
def cpl_open_system_properties() -> dict:
    """Open Windows System Properties (sysdm.cpl)."""
    return _run_cpl("sysdm.cpl", "System Properties")

@register
def cpl_open_security_and_maintenance() -> dict:
    """Open Windows Security and Maintenance (wscui.cpl)."""
    return _run_cpl("wscui.cpl", "Security and Maintenance")

@register
def cpl_open_fonts_folder() -> dict:
    """Open Windows Fonts directory (control fonts)."""
    return _run_cpl("fonts", "Fonts")


# ==========================================
# 15. WINDOWS ADMINISTRATIVE UTILITIES (15 Tools)
# ==========================================

def _run_msc_or_exe(target: str, name: str) -> dict:
    try:
        subprocess.Popen(target, shell=True)
        return {"status": "success", "message": f"Launched {name}"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to launch {name}: {e}"}

@register
def util_open_directx_diag() -> dict:
    """Launch DirectX Diagnostic Tool (dxdiag)."""
    return _run_msc_or_exe("dxdiag.exe", "DirectX Diagnostic Tool")

@register
def util_open_system_configuration() -> dict:
    """Launch System Configuration (msconfig)."""
    return _run_msc_or_exe("msconfig.exe", "System Configuration")

@register
def util_open_computer_management() -> dict:
    """Launch Computer Management (compmgmt.msc)."""
    return _run_msc_or_exe("compmgmt.msc", "Computer Management")

@register
def util_open_disk_cleanup() -> dict:
    """Launch Disk Cleanup Utility (cleanmgr.exe)."""
    return _run_msc_or_exe("cleanmgr.exe", "Disk Cleanup")

@register
def util_open_defrag_tool() -> dict:
    """Launch Drive Optimizer & Defragmenter (dfrgui.exe)."""
    return _run_msc_or_exe("dfrgui.exe", "Drive Optimizer")

@register
def util_open_cert_manager() -> dict:
    """Launch Windows Certificate Manager (certmgr.msc)."""
    return _run_msc_or_exe("certmgr.msc", "Certificate Manager")

@register
def util_open_performance_monitor() -> dict:
    """Launch Performance Monitor (perfmon.msc)."""
    return _run_msc_or_exe("perfmon.msc", "Performance Monitor")

@register
def util_open_group_policy_editor() -> dict:
    """Launch Local Group Policy Editor (gpedit.msc)."""
    return _run_msc_or_exe("gpedit.msc", "Group Policy Editor")

@register
def util_open_local_security_policy() -> dict:
    """Launch Local Security Policy (secpol.msc)."""
    return _run_msc_or_exe("secpol.msc", "Local Security Policy")

@register
def util_open_shared_folders() -> dict:
    """Launch Shared Folders Management (fsmgmt.msc)."""
    return _run_msc_or_exe("fsmgmt.msc", "Shared Folders")

@register
def util_open_print_management() -> dict:
    """Launch Print Management (printmanagement.msc)."""
    return _run_msc_or_exe("printmanagement.msc", "Print Management")

@register
def util_open_remote_desktop() -> dict:
    """Launch Remote Desktop Connection client (mstsc.exe)."""
    return _run_msc_or_exe("mstsc.exe", "Remote Desktop")

@register
def util_open_color_management() -> dict:
    """Launch Color Management (colorcpl.exe)."""
    return _run_msc_or_exe("colorcpl.exe", "Color Management")

@register
def util_open_odbc_data_sources() -> dict:
    """Launch ODBC Data Source Administrator (odbcad32.exe)."""
    return _run_msc_or_exe("odbcad32.exe", "ODBC Data Sources")

@register
def util_open_steps_recorder() -> dict:
    """Launch Problem Steps Recorder (psr.exe)."""
    return _run_msc_or_exe("psr.exe", "Steps Recorder")


# ==========================================
# 16. SPECIALIZED CURSOR & SCREEN CORNERS (16 Tools)
# ==========================================

@register
def cursor_click_screen_center() -> dict:
    """Move cursor to the center of the primary display and click."""
    w, h = pyautogui.size()
    cx, cy = w // 2, h // 2
    pyautogui.click(cx, cy)
    return {"status": "success", "position": (cx, cy), "message": f"Clicked center ({cx}, {cy})"}

@register
def cursor_move_to_center() -> dict:
    """Move cursor smoothly to center of screen."""
    w, h = pyautogui.size()
    cx, cy = w // 2, h // 2
    pyautogui.moveTo(cx, cy, duration=0.2)
    return {"status": "success", "position": (cx, cy), "message": f"Moved to center ({cx}, {cy})"}

@register
def cursor_click_top_left() -> dict:
    """Move cursor to top-left corner (10, 10) and click."""
    pyautogui.click(10, 10)
    return {"status": "success", "message": "Clicked top-left (10, 10)"}

@register
def cursor_click_top_right() -> dict:
    """Move cursor to top-right corner and click."""
    w, _ = pyautogui.size()
    pyautogui.click(w - 15, 10)
    return {"status": "success", "message": "Clicked top-right"}

@register
def cursor_click_bottom_left() -> dict:
    """Move cursor to bottom-left corner and click."""
    _, h = pyautogui.size()
    pyautogui.click(10, h - 15)
    return {"status": "success", "message": "Clicked bottom-left"}

@register
def cursor_click_bottom_right() -> dict:
    """Move cursor to bottom-right corner and click."""
    w, h = pyautogui.size()
    pyautogui.click(w - 15, h - 15)
    return {"status": "success", "message": "Clicked bottom-right"}

@register
def cursor_move_up_50px() -> dict:
    """Move cursor up by 50 pixels."""
    pyautogui.moveRel(0, -50, duration=0.1)
    return {"status": "success", "message": "Moved cursor up 50px"}

@register
def cursor_move_down_50px() -> dict:
    """Move cursor down by 50 pixels."""
    pyautogui.moveRel(0, 50, duration=0.1)
    return {"status": "success", "message": "Moved cursor down 50px"}

@register
def cursor_move_left_50px() -> dict:
    """Move cursor left by 50 pixels."""
    pyautogui.moveRel(-50, 0, duration=0.1)
    return {"status": "success", "message": "Moved cursor left 50px"}

@register
def cursor_move_right_50px() -> dict:
    """Move cursor right by 50 pixels."""
    pyautogui.moveRel(50, 0, duration=0.1)
    return {"status": "success", "message": "Moved cursor right 50px"}

@register
def cursor_triple_click() -> dict:
    """Triple-click left mouse button (selects entire paragraph)."""
    pyautogui.click(clicks=3, interval=0.1)
    return {"status": "success", "message": "Triple clicked"}

@register
def cursor_middle_click() -> dict:
    """Click middle mouse button."""
    pyautogui.middleClick()
    return {"status": "success", "message": "Middle clicked"}

@register
def cursor_drag_left_100px() -> dict:
    """Drag mouse cursor 100px to the left."""
    pyautogui.dragRel(-100, 0, duration=0.3)
    return {"status": "success", "message": "Dragged left 100px"}

@register
def cursor_drag_right_100px() -> dict:
    """Drag mouse cursor 100px to the right."""
    pyautogui.dragRel(100, 0, duration=0.3)
    return {"status": "success", "message": "Dragged right 100px"}

@register
def cursor_drag_up_100px() -> dict:
    """Drag mouse cursor 100px upwards."""
    pyautogui.dragRel(0, -100, duration=0.3)
    return {"status": "success", "message": "Dragged up 100px"}

@register
def cursor_drag_down_100px() -> dict:
    """Drag mouse cursor 100px downwards."""
    pyautogui.dragRel(0, 100, duration=0.3)
    return {"status": "success", "message": "Dragged down 100px"}


# ==========================================
# 17. ADVANCED TRIGONOMETRY & CALCULUS (18 Tools)
# ==========================================

@register
def math_asin_deg(val: float) -> dict:
    """Inverse sine (arcsin) in degrees."""
    if not -1.0 <= float(val) <= 1.0:
        return {"status": "error", "message": "Domain error: must be [-1, 1]"}
    res = math.degrees(math.asin(float(val)))
    return {"status": "success", "degrees": res, "message": f"{res:.4f}°"}

@register
def math_acos_deg(val: float) -> dict:
    """Inverse cosine (arccos) in degrees."""
    if not -1.0 <= float(val) <= 1.0:
        return {"status": "error", "message": "Domain error: must be [-1, 1]"}
    res = math.degrees(math.acos(float(val)))
    return {"status": "success", "degrees": res, "message": f"{res:.4f}°"}

@register
def math_atan_deg(val: float) -> dict:
    """Inverse tangent (arctan) in degrees."""
    res = math.degrees(math.atan(float(val)))
    return {"status": "success", "degrees": res, "message": f"{res:.4f}°"}

@register
def math_sinh_val(val: float) -> dict:
    """Hyperbolic sine sinh(x)."""
    res = math.sinh(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_cosh_val(val: float) -> dict:
    """Hyperbolic cosine cosh(x)."""
    res = math.cosh(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_tanh_val(val: float) -> dict:
    """Hyperbolic tangent tanh(x)."""
    res = math.tanh(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_exp_val(power: float) -> dict:
    """Calculate exponential e raised to power (e^x)."""
    res = math.exp(float(power))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_log2_val(val: float) -> dict:
    """Calculate base-2 logarithm log2(x)."""
    if float(val) <= 0:
        return {"status": "error", "message": "Must be > 0"}
    res = math.log2(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_comb_n_k(n: int, k: int) -> dict:
    """Calculate number of ways to choose k items from n items (nCr)."""
    res = math.comb(int(n), int(k))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_perm_n_k(n: int, k: int = None) -> dict:
    """Calculate permutations of n items taken k at a time (nPr)."""
    res = math.perm(int(n), int(k) if k is not None else None)
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_hypot_3d(x: float, y: float, z: float) -> dict:
    """Calculate 3D Euclidean distance sqrt(x^2 + y^2 + z^2)."""
    res = math.hypot(float(x), float(y), float(z))
    return {"status": "success", "result": res, "message": f"{res:.4f}"}

@register
def math_deg_to_rad(deg: float) -> dict:
    """Convert angle from degrees to radians."""
    res = math.radians(float(deg))
    return {"status": "success", "radians": res, "message": f"{res:.4f} rad"}

@register
def math_rad_to_deg(rad: float) -> dict:
    """Convert angle from radians to degrees."""
    res = math.degrees(float(rad))
    return {"status": "success", "degrees": res, "message": f"{res:.4f}°"}

@register
def math_floor_val(val: float) -> dict:
    """Floor of number (largest integer <= x)."""
    res = math.floor(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_ceil_val(val: float) -> dict:
    """Ceiling of number (smallest integer >= x)."""
    res = math.ceil(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_trunc_val(val: float) -> dict:
    """Truncate float towards zero."""
    res = math.trunc(float(val))
    return {"status": "success", "result": res, "message": str(res)}

@register
def math_is_finite(val: float) -> dict:
    """Check if float is neither an infinity nor a NaN."""
    res = math.isfinite(float(val))
    return {"status": "success", "is_finite": res, "message": str(res)}

@register
def math_is_nan(val: float) -> dict:
    """Check if value is NaN (Not a Number)."""
    res = math.isnan(float(val))
    return {"status": "success", "is_nan": res, "message": str(res)}


# ==========================================
# 18. NUMBER & CURRENCY FORMATTERS (10 Tools)
# ==========================================

@register
def format_currency_usd(amount: float) -> dict:
    """Format number as US Dollar ($1,234.56)."""
    s = f"${float(amount):,.2f}"
    return {"status": "success", "formatted": s, "message": s}

@register
def format_currency_eur(amount: float) -> dict:
    """Format number as Euro (€1,234.56)."""
    s = f"€{float(amount):,.2f}"
    return {"status": "success", "formatted": s, "message": s}

@register
def format_currency_inr(amount: float) -> dict:
    """Format number as Indian Rupee (₹1,234.56)."""
    s = f"₹{float(amount):,.2f}"
    return {"status": "success", "formatted": s, "message": s}

@register
def format_currency_gbp(amount: float) -> dict:
    """Format number as British Pound (£1,234.56)."""
    s = f"£{float(amount):,.2f}"
    return {"status": "success", "formatted": s, "message": s}

@register
def format_currency_jpy(amount: float) -> dict:
    """Format number as Japanese Yen (¥1,234)."""
    s = f"¥{int(round(float(amount))):,}"
    return {"status": "success", "formatted": s, "message": s}

@register
def format_number_commas(number: float) -> dict:
    """Format number with thousands grouping commas."""
    s = f"{float(number):,}"
    return {"status": "success", "formatted": s, "message": s}

@register
def format_seconds_to_hms(seconds: int) -> dict:
    """Format total seconds into HH:MM:SS string."""
    s = int(seconds)
    h = s // 3600
    m = (s % 3600) // 60
    sec = s % 60
    formatted = f"{h:02d}:{m:02d}:{sec:02d}"
    return {"status": "success", "formatted": formatted, "message": formatted}

@register
def format_bytes_to_kb(b: int) -> dict:
    """Convert bytes to Kilobytes."""
    kb = int(b) / 1024.0
    return {"status": "success", "kb": kb, "message": f"{kb:.2f} KB"}

@register
def format_bytes_to_mb(b: int) -> dict:
    """Convert bytes to Megabytes."""
    mb = int(b) / (1024.0 ** 2)
    return {"status": "success", "mb": mb, "message": f"{mb:.2f} MB"}

@register
def format_bytes_to_gb(b: int) -> dict:
    """Convert bytes to Gigabytes."""
    gb = int(b) / (1024.0 ** 3)
    return {"status": "success", "gb": gb, "message": f"{gb:.2f} GB"}


# ==========================================
# 19. POPULAR WEB SERVICES & WEBSITES (15 Tools)
# ==========================================

@register
def web_open_stackoverflow() -> dict:
    """Open StackOverflow."""
    return _launch("https://stackoverflow.com", "StackOverflow")

@register
def web_open_pypi() -> dict:
    """Open Python Package Index (PyPI)."""
    return _launch("https://pypi.org", "PyPI")

@register
def web_open_npm() -> dict:
    """Open Node Package Manager (NPM)."""
    return _launch("https://www.npmjs.com", "NPM")

@register
def web_open_dockerhub() -> dict:
    """Open Docker Hub."""
    return _launch("https://hub.docker.com", "Docker Hub")

@register
def web_open_huggingface() -> dict:
    """Open Hugging Face AI Models."""
    return _launch("https://huggingface.co", "Hugging Face")

@register
def web_open_arxiv() -> dict:
    """Open arXiv Computer Science papers."""
    return _launch("https://arxiv.org", "arXiv")

@register
def web_open_mdn() -> dict:
    """Open Mozilla Developer Network (MDN)."""
    return _launch("https://developer.mozilla.org", "MDN Web Docs")

@register
def web_open_netflix() -> dict:
    """Open Netflix streaming."""
    return _launch("https://www.netflix.com", "Netflix")

@register
def web_open_twitch() -> dict:
    """Open Twitch live streams."""
    return _launch("https://www.twitch.tv", "Twitch")

@register
def web_open_instagram() -> dict:
    """Open Instagram."""
    return _launch("https://www.instagram.com", "Instagram")

@register
def web_open_whatsapp_web() -> dict:
    """Open WhatsApp Web."""
    return _launch("https://web.whatsapp.com", "WhatsApp Web")

@register
def web_open_spotify_web() -> dict:
    """Open Spotify Web Player."""
    return _launch("https://open.spotify.com", "Spotify Web")

@register
def web_open_speedtest() -> dict:
    """Open Speedtest by Ookla."""
    return _launch("https://www.speedtest.net", "Speedtest")

@register
def web_open_world_clock() -> dict:
    """Open TimeAndDate World Clock."""
    return _launch("https://www.timeanddate.com/worldclock/", "World Clock")

@register
def web_open_google_translate() -> dict:
    """Open Google Translate."""
    return _launch("https://translate.google.com", "Google Translate")


# ==========================================
# 20. RANDOM DATA & GAMES (8 Tools)
# ==========================================

@register
def random_boolean() -> dict:
    """Generate a random True or False boolean."""
    val = random.choice([True, False])
    return {"status": "success", "result": val, "message": str(val)}

@register
def random_hex_token_16() -> dict:
    """Generate a cryptographically secure 16-character hex token."""
    token = secrets.token_hex(8)
    return {"status": "success", "token": token, "message": token}

@register
def random_hex_token_32() -> dict:
    """Generate a cryptographically secure 32-character hex token."""
    token = secrets.token_hex(16)
    return {"status": "success", "token": token, "message": token}

@register
def random_uuid_v4() -> dict:
    """Generate a random UUID v4 string."""
    import uuid
    u = str(uuid.uuid4())
    return {"status": "success", "uuid": u, "message": u}

@register
def random_dad_joke() -> dict:
    """Fetch or return a funny dad joke."""
    import requests
    try:
        r = requests.get("https://icanhazdadjoke.com/", headers={"Accept": "application/json"}, timeout=5)
        joke = r.json().get("joke")
        return {"status": "success", "joke": joke, "message": joke}
    except Exception:
        fallback = "Why don't skeletons fight each other? They don't have the guts."
        return {"status": "success", "joke": fallback, "message": fallback}

@register
def random_quote_motivation() -> dict:
    """Return a motivational quote."""
    quotes = [
        "The best way to predict the future is to create it. - Peter Drucker",
        "It always seems impossible until it is done. - Nelson Mandela",
        "Quality is not an act, it is a habit. - Aristotle",
        "Believe you can and you are halfway there. - Theodore Roosevelt"
    ]
    q = random.choice(quotes)
    return {"status": "success", "quote": q, "message": q}

@register
def random_gaussian_val(mean: float = 0.0, stdev: float = 1.0) -> dict:
    """Generate a random float from a Gaussian distribution."""
    val = random.gauss(float(mean), float(stdev))
    return {"status": "success", "value": val, "message": f"{val:.4f}"}

@register
def random_strong_passphrase(words_count: int = 4) -> dict:
    """Generate an XKCD-style memorable strong passphrase."""
    words = [
        "correct", "horse", "battery", "staple", "galaxy", "rocket", "nebula",
        "quantum", "cyber", "falcon", "orbit", "crystal", "matrix", "vector",
        "prism", "pulsar", "shadow", "apex", "zenith", "vortex", "cipher"
    ]
    chosen = [secrets.choice(words) for _ in range(int(words_count))]
    phrase = "-".join(chosen)
    return {"status": "success", "passphrase": phrase, "message": phrase}


# ==========================================
# 21. ADDITIONAL SYSTEM TWEAKS & CONTROLS (15 Tools)
# ==========================================

@register
def sys_get_windows_uptime_seconds() -> dict:
    """Get total system uptime in seconds."""
    import psutil, time
    uptime = time.time() - psutil.boot_time()
    return {"status": "success", "uptime_seconds": int(uptime), "message": f"{int(uptime)} seconds"}

@register
def sys_get_cpu_affinity() -> dict:
    """Get CPU core affinity mask for current process."""
    import psutil
    aff = psutil.Process().cpu_affinity()
    return {"status": "success", "affinity": aff, "message": str(aff)}

@register
def sys_get_disk_io_stats() -> dict:
    """Get aggregate disk read/write bytes and counts."""
    import psutil
    io = psutil.disk_io_counters()
    return {
        "status": "success",
        "read_mb": round(io.read_bytes / (1024**2), 2),
        "write_mb": round(io.write_bytes / (1024**2), 2),
        "read_count": io.read_count,
        "write_count": io.write_count,
        "message": f"Read: {round(io.read_bytes / (1024**2), 2)}MB, Write: {round(io.write_bytes / (1024**2), 2)}MB"
    }

@register
def sys_get_virtual_memory_stats() -> dict:
    """Get total, available, percent, and free virtual RAM."""
    import psutil
    v = psutil.virtual_memory()
    return {
        "status": "success",
        "total_mb": v.total // (1024**2),
        "available_mb": v.available // (1024**2),
        "percent_used": v.percent,
        "message": f"{v.percent}% used ({v.available // (1024**2)}MB free of {v.total // (1024**2)}MB)"
    }

@register
def sys_get_swap_memory_stats() -> dict:
    """Get Windows pagefile swap memory usage stats."""
    import psutil
    s = psutil.swap_memory()
    return {
        "status": "success",
        "total_mb": s.total // (1024**2),
        "used_mb": s.used // (1024**2),
        "free_mb": s.free // (1024**2),
        "percent_used": s.percent,
        "message": f"Swap: {s.percent}% used ({s.free // (1024**2)}MB free)"
    }

@register
def sys_get_thread_count() -> dict:
    """Get total active Windows thread count."""
    import psutil
    threads = sum(p.num_threads() for p in psutil.process_iter(['num_threads']) if p.info.get('num_threads'))
    return {"status": "success", "thread_count": threads, "message": f"{threads} active threads"}

@register
def sys_get_handle_count() -> dict:
    """Get total system handle count."""
    import psutil
    handles = sum(p.num_handles() for p in psutil.process_iter(['num_handles']) if p.info.get('num_handles'))
    return {"status": "success", "handle_count": handles, "message": f"{handles} system handles"}

@register
def sys_get_pid_current() -> dict:
    """Get process ID (PID) of this agent."""
    import os
    pid = os.getpid()
    return {"status": "success", "pid": pid, "message": f"Agent PID: {pid}"}

@register
def sys_check_admin_privileges() -> dict:
    """Check if agent process is running with Windows Administrator privileges."""
    import ctypes
    is_admin = bool(ctypes.windll.shell32.IsUserAnAdmin())
    return {"status": "success", "is_admin": is_admin, "message": f"Admin Rights: {'YES' if is_admin else 'NO'}"}

@register
def sys_get_clipboard_text_length() -> dict:
    """Get number of characters currently held in system clipboard."""
    import pyperclip
    t = pyperclip.paste()
    return {"status": "success", "chars": len(t), "message": f"{len(t)} characters in clipboard"}

@register
def sys_beep_high_pitch() -> dict:
    """Play high pitch beep (1000 Hz, 200ms) on PC speaker."""
    import ctypes
    ctypes.windll.kernel32.Beep(1000, 200)
    return {"status": "success", "message": "Played 1000Hz beep"}

@register
def sys_beep_low_pitch() -> dict:
    """Play low pitch beep (400 Hz, 200ms) on PC speaker."""
    import ctypes
    ctypes.windll.kernel32.Beep(400, 200)
    return {"status": "success", "message": "Played 400Hz beep"}

@register
def sys_get_console_title() -> dict:
    """Get current console window title."""
    import ctypes
    buf = ctypes.create_unicode_buffer(512)
    ctypes.windll.kernel32.GetConsoleTitleW(buf, 512)
    return {"status": "success", "title": buf.value, "message": buf.value}

@register
def sys_set_console_title(title: str) -> dict:
    """Set the terminal console window title."""
    import ctypes
    ctypes.windll.kernel32.SetConsoleTitleW(title)
    return {"status": "success", "title": title, "message": f"Console title set to: {title}"}

@register
def sys_clear_console_screen() -> dict:
    """Clear terminal console screen."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')
    return {"status": "success", "message": "Console cleared"}
