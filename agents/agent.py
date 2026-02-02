
class Agent:
    def __init__(self, name, goal):
        self.name = name
        self.goal = goal
        self.reputation = 0

    def think(self, context, llm):
        return llm.generate(f"{self.name} thinking about {self.goal}")
