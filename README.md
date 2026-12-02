# ⚡ ApexMind - Conscious Autonomous PC Agent (512 Deep Tools)

An advanced, hyper-aware, autonomous PC Agent powered by **Ollama** and controlled directly from **Telegram**. ApexMind gives local LLMs full agentic consciousness: environmental state analysis, goal decomposition into step-by-step plans, pre-thinking reasoning out loud, full physical and OS-level PC automation with **512 Registered Tools**, **Native Telegram Menu Autocomplete**, and **Live Real-Time Console Chat Streaming**.

---

## 📱 Telegram Command Menu & Shortcuts

The bot automatically registers native command shortcuts with Telegram so tapping the **`/`** button on mobile or desktop instantly shows the interactive menu:

| Command | Action Description |
|---|---|
| `/start` | 🚀 Start ApexMind & show interactive quick action menu |
| `/screen` | 📸 Take instant high-resolution PC screenshot |
| `/status` | 📊 Real-time PC telemetry (CPU, RAM, Battery, Disk, Uptime) |
| `/apps` | 🪟 List active desktop application windows |
| `/search` | 🌐 Search live web for facts, documentation, and news |
| `/lock` | 🔒 Lock Windows workstation immediately |
| `/mute` | 🔇 Toggle Windows audio mute |
| `/volup` | 🔊 Increase volume (+10) |
| `/voldn` | 🔉 Decrease volume (-10) |
| `/tools` | 🛠️ Show overview of all 512 deep tools |
| `/models` | 🤖 List Ollama models with 1-click model switcher |
| `/model <name>` | ⚙️ Switch active Ollama model (e.g. `/model llama3.2`) |
| `/kill <name or PID>` | 🛑 Terminate a process (e.g. `/kill notepad`) |
| `/clear` | 🧹 Reset agent conversation memory |
| `/id` | 👤 View your numeric Telegram User ID |
| `/help` | 📖 Comprehensive command guide |

---

## 🌟 Interactive Inline Menu

Below `/start`, the agent displays a 2-column interactive button pad:
- `📸 Screenshot` | `📊 System Stats`
- `🪟 Active Windows` | `🌐 Web Search`
- `🔇 Mute Audio` | `🔒 Lock PC`
- `🤖 Ollama Models` | `🛠️ 512 Tools Suite`
- `🧹 Clear Memory` | `📖 Help Guide`

---

## 🚀 How to Run

1. Copy `.env.example` to `.env` and fill in your Telegram bot token and numeric User ID:
   ```env
   TELEGRAM_BOT_TOKEN=YOUR_BOT_TOKEN_FROM_BOTFATHER
   ALLOWED_USER_IDS=your_numeric_telegram_id
   ```

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

3. Run:
   ```powershell
   python main.py
   ```
   *(Or double-click `run.bat`)*
