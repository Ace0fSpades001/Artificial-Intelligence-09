class Environment:
    def __init__(self):
        self.rooms = {'A': 'Dirty', 'B': 'Dirty', 'C': 'Dirty'}
        self.agent_location = 'A'

    def get_percept(self):
        return self.agent_location, self.rooms[self.agent_location]

    def execute_action(self, action):
        if action == 'Vacuum':
            self.rooms[self.agent_location] = 'Clean'
        elif action == 'Right' and self.agent_location == 'A':
            self.agent_location = 'B'
        elif action == 'Right' and self.agent_location == 'B':
            self.agent_location = 'C'
        elif action == 'Left' and self.agent_location == 'C':
            self.agent_location = 'B'
        elif action == 'Left' and self.agent_location == 'B':
            self.agent_location = 'A'


class SimpleReflexAgent:
    def select_action(self, percept):
        location, status = percept
        if status == 'Dirty':
            return 'Vacuum'
        if location == 'A':
            return 'Right'
        elif location == 'B':
            return 'Right'
        elif location == 'C':
            return 'Left'


env = Environment()
agent = SimpleReflexAgent()

for step in range(6):
    percept = env.get_percept()
    action = agent.select_action(percept)
    print(f"Step {step+1}: Percept={percept}, Action={action}")
    env.execute_action(action)
