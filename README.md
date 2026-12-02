<div align="center">

# ⚡ ApexMind

**Your Local AI — With Eyes, Hands, and 512 Windows PC Tools, Controlled Right From Telegram.**

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/LLM-Ollama%20Local-000000?logo=ollama&logoColor=white)](https://ollama.com/)
[![Telegram Bot](https://img.shields.io/badge/Interface-Telegram%20Bot-26A5E4?logo=telegram&logoColor=white)](https://core.telegram.org/bots)
[![Tools](https://img.shields.io/badge/Tools-512%20Registered-success)](#-512-tool-suite)
[![Hooks](https://img.shields.io/badge/Lifecycle-Hooks%20Enabled-blueviolet)](#-lifecycle-hooks)

*Think locally. Act autonomously. Watch every thought, plan, and tool execution stream live in both Telegram and your terminal.*

</div>

---

## 🎯 Why ApexMind?

Most chatbots only talk. **ApexMind operates your actual Windows PC** using local **Ollama** models (`qwen3:0.6b` or any model you pull) over a private, allowlisted **Telegram** interface.

Send a single message from your phone — *"Check my RAM, search online for today's top AI news, open Notepad, type a summary, and send me a screenshot"* — and watch ApexMind:

1. **Stream live pre-thinking** inside a Telegram blockquote container (`> ●●● Thinking Process`) with a 350ms dot pulse animation.
2. **Decompose a step-by-step plan** with situational self-awareness (`SYSTEM_PROMPT.md`).
3. **Execute any of 512 native PC & web tools** through safety-checked lifecycle hooks and loop detection.
4. **Return clean, formatted answers** and live screenshots while streaming rich telemetry to your local console.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U["Telegram User (Allowlisted ID)"] -->|Command / Task| B["ApexTelegramBot (bot/telegram_bot.py)"]
    B -->|350ms Dot Pulse + Container Stream| U
    B --> P["ConsciousPlanner (agent/planner.py)"]
    P -->|Lifecycle Events| H["HookManager (agent/hooks.py)"]
    P -->|Zero-Latency Token Stream| O["OllamaClient (agent/ollama_client.py)"]
    P -->|Trajectory & Loop Guard| S["SessionManager (agent/session_manager.py)"]
    P -->|Execute| T["Tool Registry (512 Tools)"]
    T --> PC["Windows OS (Cursor, Keyboard, Apps, WMI, Files)"]
    T --> Web["Live Web (DuckDuckGo Search + Page Reader)"]
```

---

## ✨ Key Capabilities

| Feature | Description |
|---|---|
| **Live Pre-Thinking Containers** | Streams internal Ollama `<think>` tokens in real time inside a native Telegram blockquote bubble (`●` → `●●` → `●●●`) and a Rich terminal feed. |
| **512 Registered PC & Web Tools** | Full mouse, keyboard, screenshot, window/process management, PowerShell, DuckDuckGo search, math, networking, and Windows admin utilities. |
| **Conscious System Prompt** | Externalized in [`SYSTEM_PROMPT.md`](SYSTEM_PROMPT.md) so you can tune personality, planning rules, and grounding behavior without editing code. |
| **Lifecycle Hooks Engine** | Intercept, audit, transform, or block actions across `on_user_message`, `on_plan`, `pre_tool`, `post_tool`, `on_final_answer`, and `on_error`. |
| **OpenCode-Style Resilience** | Automatic 3-repeat tool loop detection, per-tool millisecond timing, and persistent JSON session trajectories under `storage/sessions/`. |
| **Zero-Clutter Output Cleaner** | Strips stray ```` ``` ````, `'''`, and JSON wrapper leakage before displaying final replies in Telegram. |

---

## 🪝 Lifecycle Hooks

ApexMind includes a built-in async/sync **Hook Engine** (`agent/hooks.py`) plus a **Git Secret-Guard Hook** (`.githooks/pre-commit`).

### 1. Agent Lifecycle Hooks (`HookManager`)

Available hook events:
- `on_user_message` — Inspect or rewrite incoming user prompts before planning starts.
- `on_plan` — Observe or adjust the emitted `conscious_state`, `plan`, and `thought`.
- `pre_tool` — Validate, transform parameters, or block execution (`{"allow": False, "reason": "..."}`).
- `post_tool` — Audit tool results and execution latency (`duration_ms`).
- `on_final_answer` — Post-process or redact final responses before sending to Telegram.
- `on_error` — Trigger alerts or recovery logic when an inference error occurs.

> A built-in `safety_guardrail` hook is enabled by default on `pre_tool` to block catastrophic disk-wipe shell commands.

**Example: Registering custom hooks**

```python
from agent import OllamaClient, ConsciousPlanner, create_default_hooks

hooks = create_default_hooks()

@hooks.register("pre_tool")
def audit_shell_commands(ctx):
    if ctx["tool"] == "run_command":
        print(f"[AUDIT] Running shell command: {ctx['parameters']}")

@hooks.register("post_tool")
async def log_slow_tools(ctx):
    if ctx["duration_ms"] > 2000:
        print(f"[SLOW TOOL] {ctx['tool']} took {ctx['duration_ms']}ms")

planner = ConsciousPlanner(OllamaClient(), hooks=hooks)
```

### 2. Git Pre-Commit Hook (Secret Guard)

Activate the included Git pre-commit hook to block accidental commits of `.env` files or Telegram bot tokens:

```powershell
git config core.hooksPath .githooks
```

---

## 📱 Telegram Commands & Interactive Menu

ApexMind auto-registers 15 native `/` commands with Telegram on startup:

| Command | Action |
|---|---|
| `/start` | Launch ApexMind & open the 2-column quick action pad |
| `/screen` / `/screenshot` | Capture and send an instant high-res PC screenshot |
| `/status` | Live CPU, RAM, Disk, Battery, Uptime & active model |
| `/apps` | List visible desktop application windows |
| `/search <query>` | Run a live DuckDuckGo web search |
| `/lock` | Lock the Windows workstation immediately |
| `/mute` | Toggle Windows master audio mute |
| `/volup` / `/voldn` | Increase or decrease master volume (`+10` / `-10`) |
| `/kill <name or PID>` | Terminate a running process |
| `/models` | List local Ollama models with 1-click switch buttons |
| `/model <name>` | Switch active Ollama model (e.g., `/model qwen3:0.6b`) |
| `/tools` | Browse the 512-tool suite summary |
| `/clear` | Reset conversation memory & start a fresh session |
| `/id` | Print your numeric Telegram User ID |
| `/help` | Show the full command reference |

---

## 🛠️ 512-Tool Suite

<details>
<summary><strong>Click to expand all 15 tool categories (512 total functions)</strong></summary>

| Category | Module | Highlights |
|---|---|---|
| **Cursor & Mouse** | `tools/cursor_tools.py`, `extended_tools.py` | Smooth move, left/right/middle/double/triple click, drag, scroll, corner clicks |
| **Keyboard & Hotkeys** | `tools/keyboard_tools.py`, `extended_tools.py` | Typing with Unicode clipboard fallback, `F1`–`F12`, `Ctrl+C/V/Z/S`, `Win+D/R/L` |
| **Vision & Screen** | `tools/screen_tools.py` | Full/region screenshots, display resolution |
| **App & Window Control** | `tools/app_tools.py`, `extended_tools.py` | Launch 50+ apps/sites, focus, minimize, maximize, close, process list & kill |
| **Windows Deep & Admin** | `tools/windows_deep_tools.py`, `extended_tools.py` | Lock/sleep/shutdown, Control Panel `.cpl` applets, `ms-settings:` URIs, WMI hardware info |
| **System & Media** | `tools/system_tools.py`, `extended_tools.py` | CPU/RAM/Disk/Battery stats, PowerShell execution, clipboard, media & volume keys |
| **Web Search & Feeds** | `tools/search_tools.py`, `extended_tools.py` | Multi-fallback DuckDuckGo search, page text scraper, Wikipedia, weather, crypto quotes |
| **Network & Wi-Fi** | `tools/network_tools.py` | Local/public IP, ping, tracert, DNS lookup, port scanner, SSL cert check, Wi-Fi scans |
| **Files & Directories** | `tools/file_tools.py`, `extended_tools.py` | Read/write, head/tail, line count, SHA-256/MD5 checksums, copy/move/delete |
| **Text & Data Formats** | `tools/text_data_tools.py`, `extended_tools.py` | Regex, Base64, Hex, Binary, Morse, ROT13, hashing, UUID/passwords, JSON/CSV converters |
| **Math & Conversions** | `tools/math_tools.py`, `extended_tools.py` | Safe expression eval, primes, Fibonacci, trig, geometry, 50+ unit conversions |
| **Developer & Git** | `tools/developer_tools.py` | Python snippet runner, `pip` inspect/install, `git` status/log/diff/branch, HTTP GET/POST |
| **Productivity** | `tools/productivity_tools.py` | Persistent notes, to-do list manager, date/time calculators |

</details>

---

## 🚀 Quick Start

### 1. Prerequisites
- **Windows 10 / 11**
- **Python 3.12+**
- **[Ollama](https://ollama.com/)** running locally with a model installed:
  ```powershell
  ollama pull qwen3:0.6b
  ```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure Environment
Copy `.env.example` to `.env` and fill in your Telegram Bot Token (from [@BotFather](https://t.me/BotFather)) and your numeric Telegram User ID:

```env
TELEGRAM_BOT_TOKEN=YOUR_BOT_TOKEN_FROM_BOTFATHER
ALLOWED_USER_IDS=your_numeric_telegram_id

OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:0.6b

MAX_PLANNING_STEPS=8
AUTO_SEND_SCREENSHOTS=true
ENABLE_LIVE_THINKING=true
```

### 4. Launch
```powershell
python main.py
```
*(Or double-click `run.bat`)*

---

## 📁 Project Structure

```text
Tiaa/
├── .githooks/
│   └── pre-commit           # Git hook blocking accidental .env / token commits
├── agent/
│   ├── hooks.py             # Lifecycle HookManager + safety guardrails
│   ├── ollama_client.py     # Async Ollama streaming client & thinking parser
│   ├── planner.py           # Conscious ReAct loop, hook dispatch & output cleaner
│   ├── prompts.py           # Loads SYSTEM_PROMPT.md + active tool definitions
│   └── session_manager.py   # Session trajectory logging & 3-step loop detection
├── bot/
│   └── telegram_bot.py      # Telegram commands, 350ms dot pulse, Rich console logs
├── tools/
│   ├── __init__.py          # Unified 512-tool registry & safe executor
│   └── ...                  # 14 modular tool categories (PC, Web, Math, Net, Dev)
├── SYSTEM_PROMPT.md         # Editable conscious agent prompt template
├── config.py                # Typed environment configuration
├── main.py                  # Entry point & startup diagnostics banner
├── requirements.txt         # Python dependencies
└── run.bat                  # One-click Windows launcher
```
