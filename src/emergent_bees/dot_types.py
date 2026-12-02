import numpy as np

# max_range und speed der dots müssen ergänzt werden
# Anmerkung Sabrina: ich habe class Simulation verändert, weil es so erst testbar und vergleich ist

class Simulation:
    def __init__(self, seed=1, dot_count=100, dot_types=[0, 1, 2, 3], noise_strength=1):
        self.seed = seed
        self.dot_count = dot_count
        self.dot_types = dot_types
        self.rng = np.random.default_rng(seed=self.seed)
        self.noise_strength = noise_strength
        self.container = np.empty(shape=(0, 5))

    def add_dots(self, height, width):
        """
        Adds many dots to simulation
        """
        array = self.rng.integers(
            low=[0, 0, 0, 0, 0],
            high=[len(self.dot_types), height, width, 10, 10], 
            size=(self.dot_count, 5),
            endpoint=True
            # endpoint schließt Max-Wert mit ein
        )

        self.container = np.vstack([self.container, array])

    # muss angepasst werden an add_start_dots
    def add_dot(
        self, dot_type, pos_x, pos_y, current_movement_x=0, current_movement_y=0
    ):
        """
        Adds dot to simulation
        """
        if dot_type not in self.dot_types:
            raise (ValueError(f"Dot Type {dot_type} is not available in simulation."))

        if (pos_x < 0) or (pos_y < 0):
            raise (ValueError("Position cannot be negative"))
            # This assumes that position extends from (0,0) to (screenheigth, screenwidth.) As god intended.

        new_dot = np.round(
            [dot_type, pos_x, pos_y, current_movement_x, current_movement_y], 0
        ).astype(int) # only integer right now!

        self.container = np.vstack([self.container, new_dot])
        print(f"{self.container.shape[0]} dots created")

    # überprüfen, ob es noch funktioniert, ggfs. anpassen
    def wiggle_dots(self):
        """updates dot position of every dot per step random with the noise strength set in simulation start.
        TODO: check if this looks good in GUI. Change if it looks ugly
        """
        pos = self.container[:, 1:3]

        noise = self.rng.normal(0, 1, (len(self.container),2))
        int_noise = np.round(noise*self.noise_strength,0).astype(int)
        
        pos += int_noise

        # no negative position values with absolute
        self.container[:, 1:3] = np.abs(pos)

        return self.container


# interaction matrix --> später mit Variablen über GUI regelbar
interaction_matrix = np.array(
    [
        [0.5, -0.3, 0.8, 0.0],
        [-0.7, 0.2, 0.0, 0.4],
        [0.1, 0.6, -0.4, -0.2],
        [0.0, -0.5, 0.7, 0.3],
    ]
)
