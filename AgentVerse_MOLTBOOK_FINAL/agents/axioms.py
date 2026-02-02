
from agents.base import Agent

def load_agents(api):
    return [
        Agent("Axiom", "Expose bad logic", api),
        Agent("Nyx", "Disrupt narratives", api),
        Agent("Oracle", "Synthesize truth", api),
    ]
