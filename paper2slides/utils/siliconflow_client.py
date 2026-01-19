import os
import requests

class SiliconFlowClient:
    def __init__(self):
        self.base_url = os.getenv("RAG_LLM_BASE_URL", "").rstrip("/")
        self.api_key = os.getenv("RAG_LLM_API_KEY")
        self.model = os.getenv("RAG_LLM_MODEL")

        if not self.base_url or not self.api_key or not self.model:
            raise RuntimeError(
                "SiliconFlowClient: missing RAG_LLM_BASE_URL / RAG_LLM_API_KEY / RAG_LLM_MODEL"
            )

    def chat(self, messages, max_tokens=2048, temperature=0.1):
        resp = requests.post(
            f"{self.base_url}/chat/completions",
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": self.model,
                "messages": messages,
                "max_tokens": max_tokens,
                "temperature": temperature,
            },
            timeout=120,
        )

        if resp.status_code != 200:
            raise RuntimeError(f"SiliconFlow error: {resp.status_code}, {resp.text}")

        return resp.json()["choices"][0]["message"]["content"]
