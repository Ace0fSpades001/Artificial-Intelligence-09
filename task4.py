class SmartLightAgent:
    def select_action(self, percept):
        person_present, light_level = percept

        if person_present and light_level == 'Dark':
            return 'Light ON'
        else:
            return 'Light OFF'


agent = SmartLightAgent()

test_cases = [
    (True, 'Dark'),
    (True, 'Bright'),
    (False, 'Dark'),
    (False, 'Bright')
]

for percept in test_cases:
    action = agent.select_action(percept)
    print(f"Percept={percept}, Action={action}")
