import math

class Statistics:

    def __init__(self, simulation):
        self.simulation = simulation
        self.data = []

    def gather(self):
        s = 0
        d = 0
        for agent in self.simulation.get_agents():
            s += agent.x
            d += agent.x ** 2
        n = len(self.simulation.get_agents())
        mean_x = s / n
        variance_x = (d / n) - (mean_x ** 2)
        self.data.append({
            "time": self.simulation.time,
            "n_agents": n,
            "n_media": len(self.simulation.get_media()),
            "mean x": mean_x,
            "sd x": math.sqrt(variance_x),
            "mean change": self.calculate_mean_change(),
            "sd change": self.calculate_sd_change(),
            "consensus": self.calculate_participation_ratio(),
            "mean abs change": self.calculate_mean_abs_change()
        })

    def calculate_participation_ratio(self):
        agents = self.simulation.get_agents()

        x2 = 0.0
        x4 = 0.0

        for agent in agents:
            x2 += agent.x ** 2
            x4 += agent.x ** 4

        return (x2 ** 2) / (len(agents) * x4) if x4 > 0 else 0
    
        
    def calculate_mean_change(self):
        change = self.simulation.get_change()
        if len(change) > 0:
            return sum(change) / len(change)
        else:
            return 0
    
    def calculate_mean_abs_change(self):
        change = self.simulation.get_change()
        if len(change) > 0:
            return sum(abs(c) for c in change) / len(change)
        else:
            return 0

    def calculate_sd_change(self):
        change = self.simulation.get_change()
        mean_change = self.calculate_mean_change()
        variance = sum((c - mean_change) ** 2 for c in change) / len(change) if len(change) > 0 else 0
        return variance ** 0.5

    def save(self, filename):
        self.simulation.get_log().write(f"Saving statistics to {filename}")

        with open(filename, 'w') as f:
            f.write("time,n_agents,n_media,mean x,sd x,mean change,mean abs change,sd change,consensus\n")
            for entry in self.data:
                f.write(f"{entry['time']},{entry['n_agents']},{entry['n_media']},{entry['mean x']},{entry['sd x']},{entry['mean change']},{entry['mean abs change']},{entry['sd change']},{entry['consensus']}\n")