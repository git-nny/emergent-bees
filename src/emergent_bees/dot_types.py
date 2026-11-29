import numpy as np

class Dot_Mother:
    pass
    # random noise TODO

class Dot_Type(Dot_Mother):

    def __init__(self, type_id, time_to_live, max_range):
        super().init()
        self.type_id = type_id
        self.time_to_live = time_to_live
        self.max_range = max_range

    #def interact():

class dot_instance(Dot_Type):

    def __init__(self, type_id, current_position):
        super().init(type_id)
        self.current_movement = [0, 0] 
        self.current_position = current_position

# Anmerkung Sabrina: ich habe class Simulation verändert, weil es so erst testbar und vergleich ist

class Simulation:
    def __init__(self, seed=None, noise=1):
        self.dots = np.empty((0,5),dtype=int)
        self.dot_types = [0, 1, 2, 3]
        self.rng = np.random.default_rng(seed)
        self.noise_strength = noise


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

        self.dots = np.vstack([self.dots, new_dot])
        print(f"{self.dots.shape[0]} dots created")


    def wiggle_dots(self):
        """updates dot position of every dot per step random with the noise strength set in simulation start.
        TODO: check if this looks good in GUI. Change if it looks ugly
        """
        pos = self.dots[:, 1:3]

        noise = self.rng.normal(0, 1, (len(self.dots),2))
        int_noise = np.round(noise*self.noise_strength,0).astype(int)
        
        pos += int_noise

        # no negative position values with absolute
        self.dots[:, 1:3] = np.abs(pos)

        return self.dots


# interaction matrix --> später mit Variablen über GUI regelbar
interaction_matrix = np.array(
    [
        [0.5, -0.3, 0.8, 0.0],
        [-0.7, 0.2, 0.0, 0.4],
        [0.1, 0.6, -0.4, -0.2],
        [0.0, -0.5, 0.7, 0.3],
    ]
)
