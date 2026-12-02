"""
ApexMind Autonomous PC Agent Entry Point.
Integrated with OpenCode professional terminal telemetry, session trajectories,
and live streaming log display.
"""

import sys
import asyncio
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from config import (
    TELEGRAM_BOT_TOKEN,
    ALLOWED_USER_IDS,
    OLLAMA_BASE_URL,
    OLLAMA_MODEL,
    ENABLE_LIVE_THINKING,
    AUTO_SEND_SCREENSHOTS
)
from tools import TOOL_REGISTRY
from agent.ollama_client import OllamaClient
from bot.telegram_bot import ApexTelegramBot

console = Console()


def print_startup_banner(ollama_client: OllamaClient, installed_models: list):
    """Display an attractive terminal banner styled after OpenCode."""
    table = Table(show_header=False, box=None)
    table.add_column("Property", style="bold cyan", width=26)
    table.add_column("Status", style="bold white")

    table.add_row("🤖 Active Ollama Model", f"[bold green]{ollama_client.current_model}[/bold green]")
    table.add_row("🌐 Inference Endpoint", f"[dim]{OLLAMA_BASE_URL}[/dim]")
    table.add_row("👥 Authorized Users", f"[yellow]{list(ALLOWED_USER_IDS) if ALLOWED_USER_IDS else 'All Users'}[/yellow]")
    table.add_row("🛠️ Registered Tool Suite", f"[bold yellow]{len(TOOL_REGISTRY)} deep tools loaded[/bold yellow]")
    table.add_row("💭 Real-Time Pre-Thinking", "[bold green]Active (Zero-latency token streaming)[/bold green]" if ENABLE_LIVE_THINKING else "[dim]Disabled[/dim]")
    table.add_row("⚡ Dot Pulse Animation", "[bold cyan]350ms Rapid Pulse (> ●●●)[/bold cyan]")
    table.add_row("🛡️ OpenCode Resilience", "[bold green]Loop Detection & Session Trajectories Active[/bold green]")

    models_str = ", ".join([m.get("name", "") for m in installed_models]) if installed_models else "None detected"
    table.add_row("📦 Local Model Catalog", f"[dim]{models_str}[/dim]")

    panel = Panel(
        table,
        title="[bold magenta]⚡ ApexMind - OpenCode Architecture Autonomous Agent ⚡[/bold magenta]",
        subtitle=f"[dim green]Ready | {len(TOOL_REGISTRY)} Deep Tools | Telegram & Windows OS Connected[/dim green]",
        border_style="cyan"
    )
    console.print(panel)


def main():
    if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == "your_telegram_bot_token_here":
        console.print("[bold red]❌ Error: TELEGRAM_BOT_TOKEN is not configured in .env![/bold red]")
        sys.exit(1)

    ollama = OllamaClient(OLLAMA_BASE_URL, OLLAMA_MODEL)

    # Check Ollama connectivity
    try:
        installed_models = asyncio.run(ollama.list_models())
    except Exception as e:
        installed_models = []
        console.print(f"[bold yellow]⚠️ Warning: Could not reach Ollama at {OLLAMA_BASE_URL} ({e})[/bold yellow]")

    print_startup_banner(ollama, installed_models)

    # Initialize and run Telegram bot
    bot = ApexTelegramBot(TELEGRAM_BOT_TOKEN, ollama)
    try:
        bot.run()
    except (KeyboardInterrupt, SystemExit):
        console.print("\n[bold yellow]🛑 ApexMind Agent shutdown cleanly.[/bold yellow]")


if __name__ == "__main__":
    main()
