import random

class Environment:
    def __init__(self):
        self.rooms = {'A': 'Dirty', 'B': 'Dirty'}
        self.agent_location = 'A'

    def get_percept(self):
        return self.agent_location, self.rooms[self.agent_location]

    def execute_action(self, action):
        if action == 'Vacuum':
            self.rooms[self.agent_location] = 'Clean'
        elif action == 'Right':
            self.agent_location = 'B'
        elif action == 'Left':
            self.agent_location = 'A'


class SimpleReflexAgent:
    def select_action(self, percept, rooms):
        location, status = percept

        if status == 'Dirty':
            return 'Vacuum'

        if all(room == 'Clean' for room in rooms.values()):
            return random.choice(['Left', 'Right'])

        return 'Right' if location == 'A' else 'Left'


env = Environment()
agent = SimpleReflexAgent()

for step in range(6):
    percept = env.get_percept()
    action = agent.select_action(percept, env.rooms)
    print(f"Step {step+1}: Percept={percept}, Action={action}")
    env.execute_action(action)
