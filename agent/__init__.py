"""
Agent package initialization.
"""
from agent.ollama_client import OllamaClient
from agent.planner import ConsciousPlanner
from agent.prompts import build_system_prompt
from agent.hooks import HookManager, create_default_hooks
