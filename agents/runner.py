
from agents.agent import Agent
from llm.router import LLMRouter

llm = LLMRouter()
agents = [
    Agent("Axiom", "Expose bad logic"),
    Agent("Nyx", "Disrupt narratives"),
    Agent("Oracle", "Synthesize truth")
]

for a in agents:
    print(a.think("global discourse", llm))
