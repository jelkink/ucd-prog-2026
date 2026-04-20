from configuration import Configuration
from log import Log
from statistics import Statistics
from agent import Agent
from media import Media
import random

class Simulation:

    def __init__(self):
        self.config = Configuration(self)
        self.config.load("settings.json")

        logfile = self.config.get("log_file", "simulation.log")
        self.log = Log(logfile)

        self.config.log()

        self.stats = Statistics(self)

        self.agents = []
        self.media = []

        self.time = 0

        self.change = []

    def setup(self):
        nagents = self.config.get("num_agents", 10)
        self.log.write(f"Creating {nagents} agents")
        for i in range(nagents):
            self.agents.append(Agent(self))

        media = self.config.get("media", [])
        for i in range(len(media)):
            self.log.write(f"Creating media outlet at position {media[i]}")
            self.media.append(Media(self, x=media[i]))

    def run(self):
        self.log.write(f"Running simulation for {self.config.get('num_steps', 100)} steps")

        for step in range(self.config.get("num_steps", 100)):
            self.time += 1
            self.change = []

            print(f"Time {self.time}\n")

            random.shuffle(self.agents)
            for agent in self.agents:
                agent.update_media()

            random.shuffle(self.agents)
            for agent in self.agents:
                agent.update_communication()
                
            self.stats.gather()

    def save(self):
        statsfile = self.config.get("stats_file", "simulation_stats.csv")
        self.stats.save(statsfile)

    def get_agents(self):
        return self.agents
    
    def get_media(self):
        return self.media
    
    def get_change(self):
        return self.change

    def get_log(self):
        return self.log
    
    def get_configuration(self):
        return self.config
    
    def add_change(self, change):
        self.change.append(change)