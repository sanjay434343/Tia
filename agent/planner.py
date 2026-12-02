"""
Conscious ReAct & Cognitive Planning Engine for ApexAgent.
Integrated with OpenCode-style session trajectories, execution telemetry, and loop detection.
"""

import re
import json
import time
import asyncio
from typing import AsyncGenerator, Dict, Any, List, Optional
from config import MAX_PLANNING_STEPS
from agent.ollama_client import OllamaClient
from agent.prompts import build_system_prompt
from agent.session_manager import SessionManager
from agent.hooks import HookManager, create_default_hooks
from tools import execute_tool


class ConsciousPlanner:
    def __init__(self, ollama_client: OllamaClient, hooks: Optional[HookManager] = None):
        self.ollama = ollama_client
        self.system_prompt = build_system_prompt()
        self.conversation_history: List[Dict[str, str]] = []
        self.session = SessionManager()
        self.hooks = hooks or create_default_hooks()

    def clear_memory(self):
        """Reset conversation context and start new session."""
        self.conversation_history = []
        self.session = SessionManager()

    def clean_output_formatting(self, text: str) -> str:
        """Strip raw markdown fences (```, '''), JSON syntax leakage, and unneeded quotes."""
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

    def _extract_json_block(self, text: str) -> Optional[dict]:
        """Robustly locate and parse JSON blocks from model outputs."""
        if not text:
            return None

        fence_match = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.DOTALL)
        if fence_match:
            try:
                return json.loads(fence_match.group(1))
            except Exception:
                pass

        brace_match = re.search(r"(\{.*\})", text, re.DOTALL)
        if brace_match:
            candidate = brace_match.group(1).strip()
            try:
                return json.loads(candidate)
            except Exception:
                cleaned = re.sub(r",\s*\}", "}", candidate)
                cleaned = re.sub(r",\s*\]", "]", cleaned)
                try:
                    return json.loads(cleaned)
                except Exception:
                    pass

        return None

    async def _finalize_answer(
        self,
        raw_answer: str,
        raw_thinking: str,
        step_count: int,
        task_start_time: float,
        photo_path: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Clean, run `on_final_answer` hooks, log, and format final answer event."""
        cleaned = self.clean_output_formatting(raw_answer)
        hook_ctx = await self.hooks.emit(
            "on_final_answer",
            {
                "content": cleaned,
                "thinking": raw_thinking,
                "photo_path": photo_path,
                "step": step_count,
            },
        )
        final_text = hook_ctx.get("content", cleaned)
        self.session.log_event("final_answer", {"content": final_text, "thinking": raw_thinking})
        self.conversation_history.append({"role": "assistant", "content": final_text})
        return {
            "type": "final_answer",
            "content": final_text,
            "photo_path": hook_ctx.get("photo_path", photo_path),
            "thinking": raw_thinking,
            "step": step_count,
            "elapsed_sec": round(time.time() - task_start_time, 2),
        }

    async def execute_task(
        self,
        user_message: str
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """
        Execute an agentic task with OpenCode-style telemetry and lifecycle hooks:
        - {"type": "thinking_token", "token": "...", "accumulated": "..."}
        - {"type": "plan", "conscious_state": "...", "plan": [...], "step": N}
        - {"type": "tool_call", "tool": "...", "parameters": {...}, "step": N}
        - {"type": "tool_result", "tool": "...", "result": {...}, "duration_ms": N}
        - {"type": "final_answer", "content": "..."}
        """
        task_start_time = time.time()
        msg_ctx = await self.hooks.emit("on_user_message", {"message": user_message})
        user_message = msg_ctx.get("message", user_message)

        self.conversation_history.append({"role": "user", "content": user_message})
        self.session.log_event("user_message", {"message": user_message})

        step_count = 0
        latest_screenshot_path = None

        while step_count < MAX_PLANNING_STEPS:
            step_count += 1

            # 1. Stream from Ollama for zero-delay token streaming
            accumulated_thinking = []
            accumulated_content = []

            async for chunk in self.ollama.chat_stream(
                messages=self.conversation_history,
                system_prompt=self.system_prompt
            ):
                if "error" in chunk:
                    await self.hooks.emit("on_error", {"error": chunk["error"], "step": step_count})
                    yield {
                        "type": "final_answer",
                        "content": f"⚠️ **Agent Error**: {chunk['error']}"
                    }
                    return

                delta_t = chunk.get("thinking", "")
                delta_c = chunk.get("content", "")

                if delta_t:
                    accumulated_thinking.append(delta_t)
                    yield {
                        "type": "thinking_token",
                        "token": delta_t,
                        "accumulated": "".join(accumulated_thinking),
                        "step": step_count
                    }

                if delta_c:
                    accumulated_content.append(delta_c)

            raw_thinking = "".join(accumulated_thinking).strip()
            raw_content = "".join(accumulated_content).strip()

            if not raw_thinking and "<think>" in raw_content:
                match = re.search(r"<think>(.*?)</think>", raw_content, re.DOTALL)
                if match:
                    raw_thinking = match.group(1).strip()
                    raw_content = re.sub(r"<think>.*?</think>", "", raw_content, flags=re.DOTALL).strip()
                    yield {
                        "type": "thinking",
                        "content": raw_thinking,
                        "step": step_count
                    }

            # 2. Parse Cognitive JSON output
            parsed = self._extract_json_block(raw_content)

            if not parsed:
                yield await self._finalize_answer(raw_content, raw_thinking, step_count, task_start_time)
                return

            conscious_state = parsed.get("conscious_state")
            plan = parsed.get("plan")
            thought = parsed.get("thought", "")

            if conscious_state or plan or thought:
                plan_ctx = await self.hooks.emit(
                    "on_plan",
                    {
                        "conscious_state": conscious_state,
                        "plan": plan or [],
                        "thought": thought or raw_thinking,
                        "step": step_count,
                    },
                )
                yield {
                    "type": "plan",
                    "conscious_state": plan_ctx.get("conscious_state"),
                    "plan": plan_ctx.get("plan", []),
                    "thought": plan_ctx.get("thought", ""),
                    "step": step_count,
                }

            # 3. Tool Execution
            action = parsed.get("action")
            if action and isinstance(action, dict) and "tool" in action:
                tool_name = action.get("tool")
                tool_params = action.get("parameters") or {}

                # OpenCode Loop Detection
                if self.session.record_tool_call(tool_name, tool_params):
                    warning_msg = f"Loop detected: tool '{tool_name}' was called 3 times identically. Halting repeated execution."
                    yield {
                        "type": "tool_result",
                        "tool": tool_name,
                        "result": {"status": "warning", "message": warning_msg},
                        "duration_ms": 0,
                        "step": step_count
                    }
                    self.conversation_history.append({"role": "user", "content": warning_msg})
                    continue

                # Run pre_tool lifecycle hooks (guardrails / param transforms)
                pre_ctx = await self.hooks.emit(
                    "pre_tool",
                    {"tool": tool_name, "parameters": dict(tool_params), "step": step_count, "allow": True},
                )
                if pre_ctx.get("allow") is False:
                    blocked_reason = pre_ctx.get("reason", "Blocked by pre_tool hook.")
                    blocked_result = {"status": "blocked", "message": blocked_reason}
                    yield {
                        "type": "tool_result",
                        "tool": tool_name,
                        "result": blocked_result,
                        "duration_ms": 0,
                        "step": step_count,
                    }
                    self.conversation_history.append({"role": "user", "content": f"Tool blocked: {blocked_reason}"})
                    continue

                tool_params = pre_ctx.get("parameters", tool_params)

                yield {
                    "type": "tool_call",
                    "tool": tool_name,
                    "parameters": tool_params,
                    "step": step_count
                }

                tool_t0 = time.time()
                loop = asyncio.get_running_loop()
                tool_result = await loop.run_in_executor(None, execute_tool, tool_name, tool_params)
                tool_duration_ms = int((time.time() - tool_t0) * 1000)

                post_ctx = await self.hooks.emit(
                    "post_tool",
                    {
                        "tool": tool_name,
                        "parameters": tool_params,
                        "result": tool_result,
                        "duration_ms": tool_duration_ms,
                        "step": step_count,
                    },
                )
                tool_result = post_ctx.get("result", tool_result)

                yield {
                    "type": "tool_result",
                    "tool": tool_name,
                    "result": tool_result,
                    "duration_ms": tool_duration_ms,
                    "step": step_count
                }

                if tool_name == "take_screenshot" and tool_result.get("status") == "success":
                    photo_path = tool_result.get("file_path")
                    if photo_path:
                        latest_screenshot_path = photo_path
                        yield {
                            "type": "photo",
                            "path": photo_path,
                            "caption": f"📸 {tool_result.get('message', 'Screen capture')}"
                        }

                assistant_record = f"Action: {json.dumps(action)}"
                tool_observation = f"Observation for {tool_name}: {json.dumps(tool_result)}"

                self.conversation_history.append({"role": "assistant", "content": assistant_record})
                self.conversation_history.append({"role": "user", "content": tool_observation})
                self.session.log_event("tool_call", {"action": action, "result": tool_result, "duration_ms": tool_duration_ms})

                await asyncio.sleep(0.05)
                continue

            # 4. Final Answer
            final_answer = parsed.get("final_answer")
            if final_answer:
                yield await self._finalize_answer(
                    final_answer, raw_thinking, step_count, task_start_time, latest_screenshot_path
                )
                return

            yield await self._finalize_answer(
                raw_content, raw_thinking, step_count, task_start_time, latest_screenshot_path
            )
            return

        yield {
            "type": "final_answer",
            "content": f"⚠️ **Task Paused**: Maximum plan iterations ({MAX_PLANNING_STEPS}) reached.",
            "photo_path": latest_screenshot_path,
            "elapsed_sec": round(time.time() - task_start_time, 2)
        }
