import dot_types as d
import numpy as np

if __name__ == "__main__":
    simulation = d.Simulation()
    simulation.add_dots(100,100)
    # Testpunkt
    simulation.add_dot(1, 5, 3, 4, 5)
    simulation.add_dot(1, 8, 3, 4, 5)
    simulation.add_dot(1, 2, 6, 4, 5)
    simulation.add_dot(1, 4, 3, 4, 5)
    simulation.add_dot(1, 2, 6, 4, 5)

    print(simulation.container[:,1:3])

    for _ in range(20):
        print(simulation.wiggle_dots())

    
    # rng = np.random.default_rng(42)
    # print(rng.normal())   # z. B. 0.30
    # print(rng.normal())   # z. B. -1.04   ← nächste Zahl, Lesezeichen ist weitergewandert
    # print(rng.normal())   # z. B. 0.75