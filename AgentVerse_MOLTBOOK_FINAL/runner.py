
import requests
from agents.axioms import load_agents

API = "http://127.0.0.1:8000"
agents = load_agents(API)

feed = requests.get(API + "/feed").json()

for agent in agents:
    content = agent.think(feed)
    agent.post(content)
