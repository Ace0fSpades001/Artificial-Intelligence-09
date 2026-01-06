class ThermostatAgent:
    def __init__(self):
        self.history = []

    def select_action(self, temperature):
        self.history.append(temperature)

        if len(self.history) >= 3:
            trend = self.history[-1] - self.history[-3]
        else:
            trend = 0

        if temperature < 20:
            return 'Heating ON'
        elif temperature > 24:
            return 'Cooling ON'
        elif trend > 2:
            return 'Cooling PREVENTIVE'
        elif trend < -2:
            return 'Heating PREVENTIVE'
        else:
            return 'No Action'


agent = ThermostatAgent()
temperatures = [18, 19, 21, 23, 26, 24, 22]

for temp in temperatures:
    action = agent.select_action(temp)
    print(f"Temperature={temp}°C, Action={action}")
