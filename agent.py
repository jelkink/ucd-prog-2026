import random
from numpy import tanh

class Agent:

    def __init__(self, simulation, x=None):
        self.simulation = simulation
        self.x = x if x is not None else random.random() * 2 - 1
        self.epsilon = random.random() * 2
        self.tau = random.random() * (2 - self.epsilon) + self.epsilon
        self.eta = random.random() * 2

        # Create network of agents by selecting a random set of
        # neighbours from the existing agents
        max_neighbours = self.simulation.get_configuration().get("max_neighbours", 10)
        nr_of_neighbours = min(len(self.simulation.get_agents()), random.randint(1, max_neighbours))
        self.neighbours = list(set(random.choices(self.simulation.get_agents(), k = nr_of_neighbours)))

        for neighbour in self.neighbours:
            neighbour.add_neighbour(self)

    def get_degree(self):
        return len(self.neighbours)
    
    def get_position(self):
        return self.x
    
    def add_neighbour(self, agent):
        if agent not in self.neighbours:
            self.neighbours.append(agent)
    
    def communicate(self, other, media=False):
        diff = abs(self.x - other.x)
        m = other.get_degree()

        # The equations for media and regular agents are near-identical,
        # except that media influence is always maximum (0.5), while
        # that of agents depends on their degree (m).
        if not media and diff > 0:
            mu = 0.5 * tanh(m / (20 * (diff ** 2)))
        else:
            mu = 0.5

        # Update opinion depending on the convergence (epsilon) and
        # repulsion (tau) thresholds
        if diff <= self.epsilon:
            change = mu * (other.x - self.x)
        elif diff <= self.tau:
            change = 0
        else:
            change = - mu * (other.x - self.x) * (1 - abs(self.x))
        
        self.simulation.add_change(change)

        self.x += change
    
    def update_media(self):

        # Find which media are within the agent's horizon
        media = []

        for medium in self.simulation.get_media():
            if abs(medium.x - self.x) < self.eta:
                media.append(medium)

        # Pick a random media and communicate
        if (len(media) > 0):
            media_choice = random.choice(media)
            self.communicate(media_choice, media=True)

    def update_communication(self):
        # Pick a set of random neighbours for communication
        if len(self.neighbours) > 0:
            nneighbours = self.simulation.get_configuration().get("num_neighbour_interactions", 3)
            neighbour_choice = random.choices(self.neighbours, k = min(len(self.neighbours), nneighbours))

            for neighbour in neighbour_choice:
                self.communicate(neighbour, media=False)
