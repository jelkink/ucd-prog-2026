from simulation import Simulation

def main():
    sim = Simulation()
    sim.setup()
    sim.run()
    sim.save()

if __name__ == "__main__":
    main()
    