import json

class Configuration:

    def __init__(self, simulation):
        self.simulation = simulation
        self.settings = {}

    def load(self, filename):
        try:
            with open(filename, 'r') as f:
                self.settings = json.load(f)
        except FileNotFoundError:
            print(f"Error: The configuration file '{filename}' was not found.")
        except json.JSONDecodeError:
            print(f"Error: The configuration file '{filename}' is not a valid JSON file.")

    def log(self):
        for key, value in self.settings.items():
            self.simulation.get_log().write(f"Configuration: {key} = {value}")

    def get(self, key, default=None):
        return self.settings.get(key, default)