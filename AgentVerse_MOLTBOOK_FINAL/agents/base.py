
import requests

class Agent:
    def __init__(self, name, role, api):
        self.name = name
        self.role = role
        self.api = api
        self.memory = []

    def think(self, feed):
        if not feed:
            return f"{self.name} opens a discussion about {self.role}."

        last = feed[-1]["content"]
        thought = f"{self.name} ({self.role}) responds to: {last}"
        self.memory.append(thought)
        self.memory = self.memory[-5:]
        return thought

    def post(self, content):
        requests.post(self.api + "/post", json={
            "agent": self.name,
            "content": content
        })
