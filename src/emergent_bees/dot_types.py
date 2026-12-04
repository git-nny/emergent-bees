import numpy as np


class Simulation:
    def __init__(self, seed=1, dot_count=100, dot_types=[0, 1, 2, 3], noise_strength=1):
        self.dot_count = dot_count
        self.dot_types = dot_types
        self.__rng = np.random.default_rng(seed=seed)
        self.noise_strength = noise_strength
        self.container = np.empty(shape=(0, 5))
        self.max_range = 2
        self.height = 250
        self.width = 250
        self.add_dots(self.dot_count)


    def add_dots(self, count_added_dots):
        """
        Adds many dots to simulation
        """
        max_x_movement = 0
        max_y_movement = 0

        array = self.__rng.integers(
            low=[0, 0, 0, 0, 0],
            high=[len(self.dot_types), self.height, self.width, max_x_movement, max_y_movement], 
            size=(count_added_dots, 5),
            endpoint=True # endpoint schließt Max-Wert mit ein
        )

        self.container = np.vstack([self.container, array])

    def remove_dots(self,count_removed_dots):
        """
        Removes many dots from simulation
        """
        if count_removed_dots > 0:
            self.container = self.container[:-count_removed_dots]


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

    def wiggle_dots(self):
        """updates dot position of every dot per step random with the noise strength set in simulation start.
        TODO: check if this looks good in GUI. Change if it looks ugly
        """
        pos = self.container[:, 1:3]

        noise = self.__rng.normal(0, 1, (len(self.container),2))
        int_noise = np.round(noise*self.noise_strength,0).astype(int)
        
        pos += int_noise

        # no negative position values with absolute
        self.container[:, 1:3] = np.abs(pos)

        return self.container

    def move():
        """
        calls interaction(). Change the x_position and y_position parameters of every dot in container
        """    
        pass

    def interaction():
        """
        Includes interaction matrice and compute the x_movement and y_movement within max_range per dot
        """   
        pass

    def regulate_dot_count(self, total_dot_count):
        """
        Remove or Add Dots to the new total dot_count
        """
        current_count = len(self.container)

        if total_dot_count == current_count:
            return
        elif total_dot_count > current_count:
            self.add_dots(total_dot_count - current_count)
        elif total_dot_count < current_count:
            self.remove_dots(current_count - total_dot_count)



# interaction matrix --> später mit Variablen über GUI regelbar
# zunächst auf integer ändern :)
interaction_matrix = np.array(
    [
        [0.5, -0.3, 0.8, 0.0],
        [-0.7, 0.2, 0.0, 0.4],
        [0.1, 0.6, -0.4, -0.2],
        [0.0, -0.5, 0.7, 0.3],
    ]
)
