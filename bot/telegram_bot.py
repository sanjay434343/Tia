"""
Telegram Bot interface for ApexAgent.
Integrated with OpenCode professional CLI telemetry, session tracking,
instant 350ms dot pulse animation, and native container formatting.
"""

import os
import time
import asyncio
from pathlib import Path
from typing import Dict, Any, Optional

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    BotCommand,
)
from telegram.error import RetryAfter, BadRequest
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)

from config import TELEGRAM_BOT_TOKEN, ALLOWED_USER_IDS, ENABLE_LIVE_THINKING
from agent.ollama_client import OllamaClient
from agent.planner import ConsciousPlanner
from tools import execute_tool, TOOL_REGISTRY

console = Console()


class ApexTelegramBot:
    def __init__(self, token: str, ollama_client: OllamaClient):
        self.token = token
        self.ollama = ollama_client
        self.planner = ConsciousPlanner(ollama_client)
        self.app: Optional[Application] = None

    def clean_output_formatting(self, text: str) -> str:
        """Strip raw markdown fences (```, '''), JSON syntax leakage, and unneeded quotes."""
        import re, json
        if not text:
            return ""
        t = str(text).strip()

        # If text has a JSON structure with "final_answer", extract the clean string
        fa_match = re.search(r'"final_answer"\s*:\s*"((?:[^"\\]|\\.)*)"', t, re.DOTALL)
        if fa_match:
            try:
                raw_str = f'"{fa_match.group(1)}"'
                cleaned = json.loads(raw_str)
                if cleaned:
                    t = cleaned.strip()
            except Exception:
                t = fa_match.group(1).replace(r'\"', '"').replace(r'\n', '\n').strip()

        # Strip code block wrappers ```json, ```markdown, ```, ''', etc.
        t = re.sub(r"^```(?:json|markdown|text)?\s*\n?", "", t, flags=re.IGNORECASE)
        t = re.sub(r"\n?```\s*$", "", t)
        t = re.sub(r"^'''(?:json|markdown|text)?\s*\n?", "", t, flags=re.IGNORECASE)
        t = re.sub(r"\n?'''\s*$", "", t)

        # If there are stray JSON remnants without code fences
        if t.startswith("{") and '"final_answer"' in t:
            try:
                obj = json.loads(t)
                if "final_answer" in obj:
                    t = str(obj["final_answer"]).strip()
            except Exception:
                pass

        return t.strip()

    def format_container_block(self, header: str, body: str) -> str:
        """Format text inside a native Telegram blockquote container bubble."""
        lines = [f"> {header}"]
        for line in body.splitlines():
            line = line.strip()
            if line:
                lines.append(f"> _{line}_")
        return "\n".join(lines)

    def is_authorized(self, user_id: int) -> bool:
        """Check if Telegram user is allowed."""
        if not ALLOWED_USER_IDS:
            return True
        return user_id in ALLOWED_USER_IDS

    def log_event(self, title: str, details: str, style: str = "cyan", step: Optional[int] = None):
        """OpenCode-style timestamped timeline log in console."""
        timestamp = time.strftime("%H:%M:%S")
        step_badge = f"[dim][Step {step}][/dim] " if step else ""
        console.print(f"[{style}][{timestamp}][/{style}] {step_badge}[bold {style}]{title}[/bold {style}] {details}")

    def get_main_keyboard(self) -> InlineKeyboardMarkup:
        """Interactive Quick Action buttons grouped intuitively."""
        keyboard = [
            [
                InlineKeyboardButton("📸 Screenshot", callback_data="btn_screenshot"),
                InlineKeyboardButton("📊 System Stats", callback_data="btn_status"),
            ],
            [
                InlineKeyboardButton("🪟 Active Windows", callback_data="btn_apps"),
                InlineKeyboardButton("🌐 Web Search", callback_data="btn_search_prompt"),
            ],
            [
                InlineKeyboardButton("🔇 Mute Audio", callback_data="btn_mute"),
                InlineKeyboardButton("🔒 Lock PC", callback_data="btn_lock"),
            ],
            [
                InlineKeyboardButton("🤖 Ollama Models", callback_data="btn_models"),
                InlineKeyboardButton("🛠️ 512 Tools Suite", callback_data="btn_tools"),
            ],
            [
                InlineKeyboardButton("🧹 Clear Memory", callback_data="btn_clear"),
                InlineKeyboardButton("📖 Help Guide", callback_data="btn_help"),
            ]
        ]
        return InlineKeyboardMarkup(keyboard)

    async def check_auth_or_reject(self, update: Update) -> bool:
        """Reject unauthorized users with instructions."""
        user = update.effective_user
        if not user or not self.is_authorized(user.id):
            user_id = user.id if user else "Unknown"
            self.log_event("⛔ UNAUTHORIZED ATTEMPT", f"User ID: {user_id}", "red")
            msg = (
                f"⛔ **Access Denied**\n\n"
                f"Your Telegram User ID is: `{user_id}`\n\n"
                f"To authorize this account, add your ID to `ALLOWED_USER_IDS` in your `.env` file."
            )
            if update.message:
                await update.message.reply_text(msg, parse_mode=ParseMode.MARKDOWN)
            elif update.callback_query:
                await update.callback_query.answer("Unauthorized", show_alert=True)
            return False
        return True

    # ------------------ Command Handlers ------------------

    async def cmd_start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /start."""
        if not await self.check_auth_or_reject(update):
            return

        user = update.effective_user
        self.log_event("⚡ COMMAND /start", f"from @{user.username or user.first_name} ({user.id})", "green")
        welcome_text = (
            f"🧠 **ApexMind Autonomous PC Agent Online**\n\n"
            f"Welcome, **{user.first_name}**!\n"
            f"Integrated with Windows PC, armed with **{len(TOOL_REGISTRY)} tools**, and powered by Ollama (`{self.ollama.current_model}`).\n\n"
            f"**⚡ Core Capabilities:**\n"
            f"• 👁️ **Visuals**: Instant high-res screenshots (`/screen`)\n"
            f"• 📊 **Diagnostics**: Real-time CPU, RAM, Disk, Battery (`/status`)\n"
            f"• 🪟 **App & Windows**: List, focus, minimize, maximize & close (`/apps`)\n"
            f"• 🌐 **Live Web Search**: DuckDuckGo deep research (`/search`)\n"
            f"• 🖱️ **Cursor & Keyboard**: Click, drag, scroll, type & hotkeys\n"
            f"• 🔒 **Security & Sound**: Lock PC (`/lock`), Mute audio (`/mute`), Volume (`/volup`, `/voldn`)\n"
            f"• 💭 **Live Pre-Thinking**: Real-time consciousness thoughts & plan\n\n"
            f"Tap the buttons below or type any command/task naturally!"
        )
        await update.message.reply_text(
            welcome_text,
            parse_mode=ParseMode.MARKDOWN,
            reply_markup=self.get_main_keyboard()
        )

    async def cmd_id(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /id."""
        user = update.effective_user
        user_id = user.id if user else "Unknown"
        self.log_event("⚡ COMMAND /id", f"User {user_id}", "cyan")
        await update.message.reply_text(
            f"👤 **Your Telegram ID**: `{user_id}`\n"
            f"Authorized: `{'Yes' if self.is_authorized(user.id) else 'No'}`",
            parse_mode=ParseMode.MARKDOWN
        )

    async def cmd_help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /help."""
        if not await self.check_auth_or_reject(update):
            return

        user = update.effective_user
        self.log_event("⚡ COMMAND /help", f"from User {user.id}", "cyan")
        help_text = (
            f"📖 **ApexMind Command Reference ({len(TOOL_REGISTRY)} Deep Tools)**\n\n"
            f"**🖥️ PC Vision & Hardware:**\n"
            f"• `/screen` or `/screenshot` - Instant screen capture\n"
            f"• `/status` - Live CPU, RAM, Disk, Battery & Uptime\n"
            f"• `/apps` - List active desktop application windows\n"
            f"• `/lock` - Lock Windows workstation immediately\n"
            f"• `/kill <name or PID>` - Terminate process (e.g. `/kill notepad`)\n\n"
            f"**🔊 Audio & Media Shortcuts:**\n"
            f"• `/mute` - Toggle Windows audio mute\n"
            f"• `/volup` - Increase master volume (+10)\n"
            f"• `/voldn` - Decrease master volume (-10)\n\n"
            f"**🌐 Online & Agent Intelligence:**\n"
            f"• `/search <query>` - Run instant web search\n"
            f"• `/models` - List Ollama models with 1-click switcher\n"
            f"• `/model <name>` - Switch active Ollama model\n"
            f"• `/tools` - Catalog overview of all 512 tools\n"
            f"• `/clear` - Reset conversation memory context\n"
            f"• `/id` - View your numeric Telegram User ID\n\n"
            f"**💬 Autonomous Task Execution:**\n"
            f"Simply type any natural instruction! The agent will think, formulate an action plan, choose the best PC tools, execute them, and report back."
        )
        await update.message.reply_text(help_text, parse_mode=ParseMode.MARKDOWN)

    async def cmd_screenshot(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /screen or /screenshot."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("📸 SCREENSHOT REQUESTED", f"User {update.effective_user.id}", "magenta")
        status_msg = await update.message.reply_text("📸 Capturing screenshot...")
        loop = asyncio.get_running_loop()
        res = await loop.run_in_executor(None, execute_tool, "take_screenshot", {})

        if res.get("status") == "success" and res.get("file_path"):
            path = res.get("file_path")
            self.log_event("📸 SCREENSHOT TAKEN", f"{path} ({res.get('width')}x{res.get('height')})", "green")
            with open(path, "rb") as photo:
                await update.message.reply_photo(
                    photo=photo,
                    caption=f"🖥️ Resolution: {res.get('width')}x{res.get('height')}"
                )
            await status_msg.delete()
        else:
            await status_msg.edit_text(f"❌ Failed to take screenshot: {res.get('message')}")

    async def cmd_status(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /status."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("📊 STATUS REQUESTED", f"User {update.effective_user.id}", "cyan")
        loop = asyncio.get_running_loop()
        stats = await loop.run_in_executor(None, execute_tool, "get_system_stats", {})

        text = (
            f"📊 **System Status & Diagnostics**\n\n"
            f"• **OS**: {stats.get('os')}\n"
            f"• **CPU**: {stats.get('cpu_usage')}\n"
            f"• **RAM**: {stats.get('ram_usage')}\n"
            f"• **Disk**: {stats.get('disk_free')}\n"
            f"• **Battery**: {stats.get('battery')}\n"
            f"• **Uptime**: {stats.get('uptime')}\n"
            f"• **Active Ollama Model**: `{self.ollama.current_model}`\n"
            f"• **Total Tools Ready**: `{len(TOOL_REGISTRY)}`"
        )
        await update.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)

    async def cmd_apps(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /apps."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("🪟 APPS REQUESTED", f"User {update.effective_user.id}", "cyan")
        loop = asyncio.get_running_loop()
        res = await loop.run_in_executor(None, execute_tool, "list_windows", {})

        windows = res.get("windows", [])
        if not windows:
            await update.message.reply_text("ℹ️ No visible desktop application windows detected.")
            return

        lines = ["🪟 **Active Desktop Windows:**\n"]
        for i, w in enumerate(windows[:15], 1):
            title = w["title"]
            active_badge = "🟢 (Active)" if w.get("is_active") else ""
            lines.append(f"{i}. `{title}` {active_badge}")

        await update.message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)

    async def cmd_lock(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /lock."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("🔒 WORKSTATION LOCKED", f"User {update.effective_user.id}", "yellow")
        execute_tool("win_lock_workstation", {})
        await update.message.reply_text("🔒 Windows Workstation locked successfully.")

    async def cmd_mute(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /mute."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("🔇 AUDIO MUTE TOGGLED", f"User {update.effective_user.id}", "yellow")
        execute_tool("control_volume", {"action": "mute"})
        await update.message.reply_text("🔇 Toggled Windows audio mute.")

    async def cmd_volup(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /volup."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("🔊 VOLUME UP", f"User {update.effective_user.id}", "green")
        execute_tool("media_volume_up_10", {})
        await update.message.reply_text("🔊 Volume increased (+10).")

    async def cmd_voldn(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /voldn."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("🔉 VOLUME DOWN", f"User {update.effective_user.id}", "green")
        execute_tool("media_volume_down_10", {})
        await update.message.reply_text("🔉 Volume decreased (-10).")

    async def cmd_tools(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /tools."""
        if not await self.check_auth_or_reject(update):
            return

        self.log_event("🛠️ TOOLS OVERVIEW", f"User {update.effective_user.id}", "cyan")
        tools_summary = (
            f"🛠️ **ApexMind Tool Catalog ({len(TOOL_REGISTRY)} Deep Tools)**\n\n"
            f"• 🖱️ **Mouse & Cursor**: 23 tools (Click, Drag, Corners, Relative moves)\n"
            f"• ⌨️ **Keyboard & Hotkeys**: 33 tools (Typing, F1-F12, Combos, Shortcuts)\n"
            f"• 🚀 **App Launchers**: 50 tools (Notepad, Chrome, Office, VLC, etc.)\n"
            f"• 🔊 **Media & Audio**: 20 tools (Play/Pause, Tracks, Volume +/-)\n"
            f"• ⚙️ **Windows Settings**: 28 tools (Display, Battery, WiFi, Security)\n"
            f"• 🎛️ **Control Panel & Admin**: 30 tools (cpl, dxdiag, regedit, msconfig)\n"
            f"• 💻 **Telemetry & WMI/CIM**: 25 tools (CPU, RAM, Disks, Hotfixes, Drivers)\n"
            f"• 🌐 **Network & Diagnostics**: 25 tools (Ping, Trace, IP, Ports, WiFi)\n"
            f"• 🔍 **Online Search**: 20 tools (DuckDuckGo, Wikipedia, Crypto, Weather)\n"
            f"• 📁 **Files & Folders**: 35 tools (Checksums, Head, Tail, Copy, Zip)\n"
            f"• 🔡 **Text, Encoders & Ciphers**: 35 tools (Base64, Hex, ROT13, Regex)\n"
            f"• 📐 **Math & Geometry**: 45 tools (Primes, Fib, Trig, Calculus)\n"
            f"• ⚖️ **Unit Conversions**: 50 tools (Length, Weight, Speed, Bytes, Temp)\n"
            f"• 👨‍💻 **Developer Utilities**: 20 tools (Python Exec, Pip, Git, Curl)\n"
            f"• 🎲 **Random Generators**: 15 tools (Dice, Coins, Hex, Passphrases)\n\n"
            f"All 512 tools are callable autonomously or in natural language!"
        )
        await update.message.reply_text(tools_summary, parse_mode=ParseMode.MARKDOWN)

    async def cmd_kill(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /kill <name_or_pid>."""
        if not await self.check_auth_or_reject(update):
            return

        if not context.args:
            await update.message.reply_text("Usage: `/kill <app_name or PID>`\nExample: `/kill notepad`", parse_mode=ParseMode.MARKDOWN)
            return

        target = context.args[0]
        self.log_event("🛑 KILL REQUESTED", f"Target: '{target}' by User {update.effective_user.id}", "yellow")
        loop = asyncio.get_running_loop()
        res = await loop.run_in_executor(None, execute_tool, "kill_process", {"name_or_pid": target})
        emoji = "✅" if res.get("status") == "success" else "❌"
        await update.message.reply_text(f"{emoji} {res.get('message')}")

    async def cmd_search(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /search <query>."""
        if not await self.check_auth_or_reject(update):
            return

        query = " ".join(context.args).strip() if context.args else ""
        if not query:
            await update.message.reply_text("Usage: `/search <query>`\nExample: `/search latest space news`", parse_mode=ParseMode.MARKDOWN)
            return

        self.log_event("🌐 SEARCH REQUESTED", f"Query: '{query}'", "blue")
        status_msg = await update.message.reply_text(f"🔍 Searching the web for: `{query}`...", parse_mode=ParseMode.MARKDOWN)
        loop = asyncio.get_running_loop()
        res = await loop.run_in_executor(None, execute_tool, "web_search", {"query": query, "max_results": 4})

        if res.get("status") == "success" and res.get("results"):
            text = f"🌐 **Search Results for:** `{query}`\n\n{res.get('message')}"
            await status_msg.edit_text(text, parse_mode=ParseMode.MARKDOWN, disable_web_page_preview=True)
        else:
            await status_msg.edit_text(f"❌ {res.get('message', 'No results found.')}")

    async def cmd_models(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /models."""
        if not await self.check_auth_or_reject(update):
            return

        models = await self.ollama.list_models()
        if not models:
            await update.message.reply_text("⚠️ No Ollama models found. Ensure Ollama is running.")
            return

        lines = [f"🤖 **Installed Ollama Models:**\n(Current: `{self.ollama.current_model}`)\n"]
        keyboard = []
        for m in models:
            name = m.get("name")
            size_mb = m.get("size", 0) // (1024 * 1024)
            lines.append(f"• `{name}` ({size_mb} MB)")
            keyboard.append([InlineKeyboardButton(f"Select {name}", callback_data=f"set_model_{name}")])

        reply_markup = InlineKeyboardMarkup(keyboard)
        await update.message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN, reply_markup=reply_markup)

    async def cmd_model(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /model <name>."""
        if not await self.check_auth_or_reject(update):
            return

        if not context.args:
            await update.message.reply_text(f"Current model: `{self.ollama.current_model}`\nUsage: `/model <name>`", parse_mode=ParseMode.MARKDOWN)
            return

        new_model = context.args[0].strip()
        self.ollama.set_model(new_model)
        self.log_event("🤖 MODEL SWITCHED", f"Active model is now '{new_model}'", "green")
        await update.message.reply_text(f"✅ Active model switched to: `{new_model}`", parse_mode=ParseMode.MARKDOWN)

    async def cmd_clear(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for /clear."""
        if not await self.check_auth_or_reject(update):
            return

        self.planner.clear_memory()
        self.log_event("🧹 MEMORY CLEARED", f"by User {update.effective_user.id}", "yellow")
        await update.message.reply_text("🧹 Agent conversation memory has been cleared.")

    # ------------------ Callback Queries ------------------

    async def on_callback_query(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for inline button clicks."""
        query = update.callback_query
        await query.answer()

        if not await self.check_auth_or_reject(update):
            return

        data = query.data
        self.log_event("🔘 BUTTON CLICKED", f"{data} by User {update.effective_user.id}", "cyan")

        if data == "btn_screenshot":
            loop = asyncio.get_running_loop()
            res = await loop.run_in_executor(None, execute_tool, "take_screenshot", {})
            if res.get("status") == "success" and res.get("file_path"):
                with open(res.get("file_path"), "rb") as photo:
                    await query.message.reply_photo(photo=photo, caption="📸 Screen Capture")
        elif data == "btn_status":
            loop = asyncio.get_running_loop()
            stats = await loop.run_in_executor(None, execute_tool, "get_system_stats", {})
            text = (
                f"📊 **System Status**\n\n"
                f"• **OS**: {stats.get('os')}\n"
                f"• **CPU**: {stats.get('cpu_usage')}\n"
                f"• **RAM**: {stats.get('ram_usage')}\n"
                f"• **Disk**: {stats.get('disk_free')}\n"
                f"• **Battery**: {stats.get('battery')}\n"
                f"• **Uptime**: {stats.get('uptime')}\n"
                f"• **Tools Available**: `{len(TOOL_REGISTRY)}`"
            )
            await query.message.reply_text(text, parse_mode=ParseMode.MARKDOWN)
        elif data == "btn_apps":
            loop = asyncio.get_running_loop()
            res = await loop.run_in_executor(None, execute_tool, "list_windows", {})
            windows = res.get("windows", [])
            lines = ["🪟 **Active Desktop Windows:**\n"]
            for i, w in enumerate(windows[:12], 1):
                lines.append(f"{i}. `{w['title']}`")
            await query.message.reply_text("\n".join(lines), parse_mode=ParseMode.MARKDOWN)
        elif data == "btn_search_prompt":
            await query.message.reply_text("🌐 To search the web, type:\n`/search <your query>`\nExample: `/search today tech news`", parse_mode=ParseMode.MARKDOWN)
        elif data == "btn_mute":
            execute_tool("control_volume", {"action": "mute"})
            await query.message.reply_text("🔇 Toggled Windows audio mute.")
        elif data == "btn_lock":
            execute_tool("win_lock_workstation", {})
            await query.message.reply_text("🔒 Workstation locked.")
        elif data == "btn_tools":
            await self.cmd_tools(update, context)
        elif data == "btn_help":
            await self.cmd_help(update, context)
        elif data == "btn_models":
            await self.cmd_models(update, context)
        elif data == "btn_clear":
            self.planner.clear_memory()
            await query.message.reply_text("🧹 Agent conversation memory reset.")
        elif data.startswith("set_model_"):
            new_model = data.replace("set_model_", "").strip()
            self.ollama.set_model(new_model)
            await query.message.reply_text(f"✅ Switched to model: `{new_model}`", parse_mode=ParseMode.MARKDOWN)

    # ------------------ Autonomous Agent Chat Handler ------------------

    async def on_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handler for normal text messages. Runs the cognitive loop with OpenCode telemetry & live stream."""
        if not await self.check_auth_or_reject(update):
            return

        user_text = update.message.text.strip()
        if not user_text:
            return

        user = update.effective_user
        username_str = f"@{user.username}" if user.username else user.first_name

        # --- LIVE OpenCode-Style CONSOLE LOG: Incoming Message ---
        console.print(Panel(
            f"[bold white]{user_text}[/bold white]",
            title=f"[bold green]💬 Incoming Prompt | {username_str} (ID: {user.id})[/bold green]",
            subtitle=f"[dim]Session: {self.planner.session.session_id} | Model: {self.ollama.current_model}[/dim]",
            border_style="green"
        ))

        # Send initial status message to Telegram with high-speed centered dot animation
        dot_frames = ["●", "●●", "●●●", "●●"]
        dot_idx = 0
        status_msg = await update.message.reply_text("●", parse_mode=ParseMode.MARKDOWN)

        thinking_buffer = []
        plan_steps = []
        actions_log = []
        last_edit_time = 0.0
        is_processing = True

        async def update_live_status(extra_text: str = ""):
            nonlocal last_edit_time, dot_idx
            now = time.time()
            if now - last_edit_time < 0.35:
                return  # Fast 350ms throttle for rapid, ultra-smooth animation
            last_edit_time = now

            dot_idx += 1
            frame = dot_frames[dot_idx % len(dot_frames)]

            sections = []
            if thinking_buffer:
                clean_think = thinking_buffer[-1]
                if len(clean_think) > 350:
                    clean_think = clean_think[:347] + "..."
                # Native Telegram Blockquote Container inside message bubble
                sections.append(self.format_container_block(f"{frame} *Thinking Process:*", clean_think))
            else:
                sections.append(f"> {frame}")

            if plan_steps:
                steps_formatted = "\n".join(f"• {s}" for s in plan_steps[:5])
                sections.append(f"📋 *Action Plan:*\n{steps_formatted}")

            if actions_log:
                last_action = actions_log[-1]
                sections.append(f"⚙️ *Status:* {last_action}")

            if extra_text:
                sections.append(extra_text)

            combined = "\n\n".join(sections)
            if not combined.strip():
                combined = f"> {frame}"

            combined = combined[:3900]
            try:
                await status_msg.edit_text(combined, parse_mode=ParseMode.MARKDOWN)
            except RetryAfter as e:
                await asyncio.sleep(e.retry_after)
            except BadRequest:
                pass
            except Exception:
                pass

        async def dot_animator():
            """High-speed 350ms dot pulse animation while processing."""
            nonlocal dot_idx
            while is_processing:
                await asyncio.sleep(0.35)
                if not is_processing:
                    break
                dot_idx += 1
                frame = dot_frames[dot_idx % len(dot_frames)]
                try:
                    if not thinking_buffer and not actions_log:
                        await status_msg.edit_text(f"> {frame}", parse_mode=ParseMode.MARKDOWN)
                    else:
                        await update_live_status()
                except RetryAfter as e:
                    await asyncio.sleep(e.retry_after)
                except BadRequest:
                    pass
                except Exception:
                    pass

        animator_task = asyncio.create_task(dot_animator())

        try:
            final_content = None
            captured_photos = []
            has_printed_think_header = False

            async for event in self.planner.execute_task(user_text):
                event_type = event.get("type")
                step_num = event.get("step")

                if event_type == "thinking_token":
                    token = event.get("token", "")
                    accum = event.get("accumulated", "")
                    if ENABLE_LIVE_THINKING:
                        if not has_printed_think_header:
                            console.print(f"[bold cyan]● [Step {step_num}] Live Pre-Thinking:[/bold cyan] ", end="")
                            has_printed_think_header = True
                        thinking_buffer = [accum]
                        console.print(token, end="", style="italic cyan", highlight=False)
                        await update_live_status()

                elif event_type == "thinking":
                    thinking_text = event.get("content", "").strip()
                    if thinking_text and ENABLE_LIVE_THINKING:
                        thinking_buffer = [thinking_text]
                        if not has_printed_think_header:
                            console.print(Panel(
                                f"[italic cyan]{thinking_text}[/italic cyan]",
                                title=f"[bold cyan]●●● Ollama Pre-Thinking Process [Step {step_num}][/bold cyan]",
                                border_style="cyan"
                            ))
                        await update_live_status()

                elif event_type == "plan":
                    if has_printed_think_header:
                        console.print()
                        has_printed_think_header = False
                    p = event.get("plan", [])
                    if p:
                        plan_steps = p
                        self.log_event("📋 TASK PLAN", f"{p}", "yellow", step=step_num)
                    state = event.get("conscious_state")
                    if state:
                        actions_log.append(f"State: {state}")
                        self.log_event("👁️ CONSCIOUS STATE", f"{state}", "blue", step=step_num)
                    thought = event.get("thought")
                    if thought:
                        thinking_buffer.append(thought)
                    await update_live_status()

                elif event_type == "tool_call":
                    if has_printed_think_header:
                        console.print()
                        has_printed_think_header = False
                    tool = event.get("tool")
                    params = event.get("parameters", {})
                    actions_log.append(f"Invoking `{tool}`...")
                    self.log_event("⚙️ EXECUTING TOOL", f"[bold yellow]{tool}[/bold yellow]({params})", "yellow", step=step_num)
                    await update_live_status()

                elif event_type == "tool_result":
                    tool = event.get("tool")
                    result = event.get("result", {})
                    dur_ms = event.get("duration_ms", 0)
                    msg = result.get("message", "Completed")
                    actions_log.append(f"Completed `{tool}`: {msg[:100]}")
                    self.log_event("✔ TOOL COMPLETED", f"[green]{tool}[/green] in {dur_ms}ms -> {msg[:120]}", "green", step=step_num)
                    await update_live_status()

                elif event_type == "photo":
                    photo_path = event.get("path")
                    if photo_path and Path(photo_path).exists():
                        captured_photos.append(photo_path)
                        self.log_event("📸 SENDING PHOTO", f"{photo_path}", "magenta")
                        with open(photo_path, "rb") as f:
                            await update.message.reply_photo(
                                photo=f,
                                caption=event.get("caption", "📸 Visual Confirmation")
                            )

                elif event_type == "final_answer":
                    if has_printed_think_header:
                        console.print()
                        has_printed_think_header = False
                    final_content = event.get("content", "")
                    photo_p = event.get("photo_path")
                    if photo_p and photo_p not in captured_photos and Path(photo_p).exists():
                        with open(photo_p, "rb") as f:
                            await update.message.reply_photo(photo=f, caption="📸 Task Visual")

            # Stop dot animator
            is_processing = False
            animator_task.cancel()

            # Finalize reply (Show both Pre-Thinking Container and Clean Final Answer)
            if final_content:
                clean_final = self.clean_output_formatting(final_content)

                if thinking_buffer:
                    latest_thinking = thinking_buffer[-1].strip()
                    if len(latest_thinking) > 900:
                        latest_thinking = latest_thinking[:897] + "..."
                    thinking_container = self.format_container_block("●●● *Thinking Process:*", latest_thinking)
                    full_display = f"{thinking_container}\n\n━━━━━━━━━━━━━━━━━━━━\n\n{clean_final}"
                else:
                    full_display = clean_final

                console.print(Panel(
                    f"[bold white]{clean_final[:500]}{'...' if len(clean_final) > 500 else ''}[/bold white]",
                    title="[bold green]💬 Agent Final Reply to Telegram[/bold green]",
                    border_style="green"
                ))

                if len(full_display) <= 3800:
                    try:
                        await status_msg.edit_text(full_display, parse_mode=ParseMode.MARKDOWN)
                    except Exception:
                        await status_msg.edit_text(full_display)
                else:
                    await status_msg.delete()
                    for i in range(0, len(full_display), 3800):
                        chunk = full_display[i:i+3800]
                        await update.message.reply_text(chunk, parse_mode=ParseMode.MARKDOWN)
            else:
                await status_msg.edit_text("✅ Task complete.")

        except Exception as e:
            is_processing = False
            try:
                animator_task.cancel()
            except Exception:
                pass
            error_msg = f"❌ **An unexpected error occurred:**\n`{str(e)}`"
            self.log_event("❌ ERROR", f"{e}", "red")
            try:
                await status_msg.edit_text(error_msg, parse_mode=ParseMode.MARKDOWN)
            except Exception:
                await update.message.reply_text(error_msg)

    async def post_init(self, application: Application):
        """Auto-register native Telegram command menu buttons with BotFather/Telegram servers."""
        commands = [
            BotCommand("start", "🚀 Start ApexMind & show quick menu"),
            BotCommand("screen", "📸 Take instant high-res screenshot"),
            BotCommand("status", "📊 PC telemetry (CPU, RAM, Battery, Disk)"),
            BotCommand("apps", "🪟 List active desktop application windows"),
            BotCommand("search", "🌐 Search live web for facts and news"),
            BotCommand("lock", "🔒 Lock Windows workstation immediately"),
            BotCommand("mute", "🔇 Toggle Windows audio mute"),
            BotCommand("volup", "🔊 Increase volume (+10)"),
            BotCommand("voldn", "🔉 Decrease volume (-10)"),
            BotCommand("kill", "🛑 Terminate process by name or PID"),
            BotCommand("models", "🤖 List & switch Ollama models"),
            BotCommand("tools", "🛠️ Show 512 tools catalog & stats"),
            BotCommand("clear", "🧹 Reset agent memory context"),
            BotCommand("id", "👤 Show your Telegram User ID"),
            BotCommand("help", "📖 Comprehensive command guide"),
        ]
        try:
            await application.bot.set_my_commands(commands)
            self.log_event("✨ TELEGRAM MENU REGISTERED", f"Loaded {len(commands)} command shortcuts", "green")
        except Exception as e:
            self.log_event("⚠️ MENU REGISTRATION WARNING", f"{e}", "yellow")

    def run(self):
        """Start the Telegram Bot in polling mode with native command registration."""
        if not self.token:
            console.print("[bold red][ERROR] TELEGRAM_BOT_TOKEN is missing or empty in .env![/bold red]")
            return

        self.app = Application.builder().token(self.token).post_init(self.post_init).build()

        # Register commands
        self.app.add_handler(CommandHandler("start", self.cmd_start))
        self.app.add_handler(CommandHandler("help", self.cmd_help))
        self.app.add_handler(CommandHandler("id", self.cmd_id))
        self.app.add_handler(CommandHandler("status", self.cmd_status))
        self.app.add_handler(CommandHandler("screen", self.cmd_screenshot))
        self.app.add_handler(CommandHandler("screenshot", self.cmd_screenshot))
        self.app.add_handler(CommandHandler("apps", self.cmd_apps))
        self.app.add_handler(CommandHandler("lock", self.cmd_lock))
        self.app.add_handler(CommandHandler("mute", self.cmd_mute))
        self.app.add_handler(CommandHandler("volup", self.cmd_volup))
        self.app.add_handler(CommandHandler("voldn", self.cmd_voldn))
        self.app.add_handler(CommandHandler("tools", self.cmd_tools))
        self.app.add_handler(CommandHandler("kill", self.cmd_kill))
        self.app.add_handler(CommandHandler("search", self.cmd_search))
        self.app.add_handler(CommandHandler("models", self.cmd_models))
        self.app.add_handler(CommandHandler("model", self.cmd_model))
        self.app.add_handler(CommandHandler("clear", self.cmd_clear))

        # Register callback queries and text messages
        self.app.add_handler(CallbackQueryHandler(self.on_callback_query))
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.on_message))

        console.print("[bold green]🚀 Bot is listening on Telegram... Press Ctrl+C to terminate.[/bold green]\n")
        self.app.run_polling(drop_pending_updates=True)
