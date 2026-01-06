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
    def __init__(self):
        self.clean_count = 0

    def select_action(self, percept):
        location, status = percept
        if status == 'Dirty':
            self.clean_count += 1
            return 'Vacuum'
        return 'Right' if location == 'A' else 'Left'


env = Environment()
agent = SimpleReflexAgent()

for step in range(6):
    percept = env.get_percept()
    action = agent.select_action(percept)
    print(f"Step {step+1}: Percept={percept}, Action={action}")
    env.execute_action(action)

print("Total Cleaning Actions:", agent.clean_count)
