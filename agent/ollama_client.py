"""
Asynchronous Ollama API client with thinking extraction and model switching.
"""

import re
import json
from typing import List, Dict, Any, Optional, AsyncGenerator
import aiohttp
from config import OLLAMA_BASE_URL, OLLAMA_MODEL


class OllamaClient:
    def __init__(self, base_url: str = OLLAMA_BASE_URL, default_model: str = OLLAMA_MODEL):
        self.base_url = base_url.rstrip("/")
        self.current_model = default_model

    async def list_models(self) -> List[Dict[str, Any]]:
        """Fetch list of all installed Ollama models."""
        url = f"{self.base_url}/api/tags"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
                    if resp.status == 200:
                        data = await resp.json()
                        return data.get("models", [])
        except Exception as e:
            print(f"[OllamaClient] Error fetching models: {e}")
        return []

    def set_model(self, model_name: str):
        """Switch active model."""
        self.current_model = model_name

    async def chat(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.3,
        system_prompt: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Send a chat completion request to Ollama and extract thinking + response text.
        """
        url = f"{self.base_url}/api/chat"
        payload_messages = []
        if system_prompt:
            payload_messages.append({"role": "system", "content": system_prompt})
        payload_messages.extend(messages)

        payload = {
            "model": self.current_model,
            "messages": payload_messages,
            "stream": False,
            "options": {
                "temperature": temperature,
            }
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    url,
                    json=payload,
                    timeout=aiohttp.ClientTimeout(total=120)
                ) as resp:
                    if resp.status != 200:
                        err_text = await resp.text()
                        return {
                            "status": "error",
                            "error": f"Ollama HTTP {resp.status}: {err_text}",
                            "content": f"Ollama error ({resp.status})",
                            "thinking": ""
                        }

                    data = await resp.json()
                    msg = data.get("message", {})
                    content = msg.get("content", "")
                    raw_thinking = msg.get("thinking") or data.get("thinking") or ""

                    # If Ollama didn't return a separate thinking field, inspect content for <think> tags
                    if not raw_thinking and "<think>" in content:
                        match = re.search(r"<think>(.*?)</think>", content, re.DOTALL)
                        if match:
                            raw_thinking = match.group(1).strip()
                            content = re.sub(r"<think>.*?</think>", "", content, flags=re.DOTALL).strip()

                    return {
                        "status": "success",
                        "model": self.current_model,
                        "content": content.strip(),
                        "thinking": raw_thinking.strip()
                    }
        except Exception as e:
            return {
                "status": "error",
                "error": str(e),
                "content": f"Failed to connect to Ollama: {str(e)}",
                "thinking": ""
            }

    async def chat_stream(
        self,
        messages: List[Dict[str, str]],
        system_prompt: Optional[str] = None
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """
        Stream chat chunks from Ollama, yielding tokens for both thinking and content.
        """
        url = f"{self.base_url}/api/chat"
        payload_messages = []
        if system_prompt:
            payload_messages.append({"role": "system", "content": system_prompt})
        payload_messages.extend(messages)

        payload = {
            "model": self.current_model,
            "messages": payload_messages,
            "stream": True,
            "options": {"temperature": 0.3}
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload, timeout=aiohttp.ClientTimeout(total=180)) as resp:
                    if resp.status != 200:
                        yield {"error": f"Ollama error {resp.status}"}
                        return

                    async for line in resp.content:
                        if not line:
                            continue
                        try:
                            chunk = json.loads(line.decode("utf-8"))
                            msg = chunk.get("message", {})
                            delta_content = msg.get("content", "")
                            delta_thinking = msg.get("thinking", "") or chunk.get("thinking", "")
                            is_done = chunk.get("done", False)

                            yield {
                                "content": delta_content,
                                "thinking": delta_thinking,
                                "done": is_done
                            }
                        except Exception:
                            continue
        except Exception as e:
            yield {"error": str(e)}
