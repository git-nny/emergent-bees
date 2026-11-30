import numpy as np

class DotMother:
    pass
    # random noise TODO

class DotType(DotMother):

    def __init__(self, type_id, time_to_live, max_range):
        super().init()
        self.type_id = type_id
        self.time_to_live = time_to_live
        self.max_range = max_range

    #def interact():

class DotInstance(DotType):

    def __init__(self, type_id, current_position):
        super().__init__(type_id)
        self.current_movement = [0, 0] 
        self.current_position = current_position


class CreateSimulation:
    def __init__(self, seed=1, dots=100, dot_types=[0, 1, 2, 3]):
        self.seed = seed
        self.dots = dots
        self.dot_types = dot_types
        self.rng = np.random.default_rng(seed=self.seed)

    def add_start_dots(self, height, width):

        array = self.rng.integer(
            low=[0, 0, 0, 0, 0],
            high=[len(self.dot_types), height, width, 10, 10], 
            size=(self.dots, 5),
            endpoint=True
            # endpoint schließt Max-Wert mit ein
        )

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

        new_dot = np.array(
            [dot_type, pos_x, pos_y, current_movement_x, current_movement_y]
        )

        if self.dots is not None:
            self.dots = np.vstack([self.dots, new_dot])
            print(f"{self.dots.shape[0]} dots created")

        else:
            self.dots = new_dot

    def wiggle_dots(self, noise_strength=1):
        """updates available dot position per step with the noise strength set in simulation start.
        TODO: check if this looks good in GUI. Change if it looks ugly
        """

        noise = self.rng.normal(0, 1, 2)
        noise_x = int(noise[0] * noise_strength)
        noise_y = int(noise[1] * noise_strength)

        try:
            self.dots[:, 1:3] += np.array([noise_x, noise_y])

        except IndexError:
            self.dots[1:3] += np.array([noise_x, noise_y])

        except TypeError as e:
            print(f"{e}. Are there dots available to wiggle?")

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
