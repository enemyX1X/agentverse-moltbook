
import os
from llm.openrouter_client import OpenRouterClient
from llm.local_client import LocalClient

class LLMRouter:
    def __init__(self):
        if os.getenv("OPENROUTER_API_KEY"):
            self.client = OpenRouterClient()
        else:
            self.client = LocalClient()

    def generate(self, prompt):
        return self.client.generate(prompt)
