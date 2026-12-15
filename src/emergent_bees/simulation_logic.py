import math

import numpy as np


class Simulation:
    def __init__(self, interaction_matrix, seed=1, dot_count=100, dot_types=[0, 1, 2, 3], noise_strength=1):
        self.interaction_matrix = interaction_matrix
        self.dot_count = dot_count
        self.dot_types = dot_types
        self.__rng = np.random.default_rng(seed=seed)
        self.noise_strength = noise_strength
        self.container = np.empty(shape=(0, 5))
        self.max_range = 30
        self.friction = 0.75
        self.height = 600
        self.width = 600
        self.add_dots(self.dot_count)

    def update_interaction_matrix(self, new_matrix):
        self.interaction_matrix = new_matrix
        # Wird später wichtig, wenn sich die Interaktionsmatrix im Laufe der Simulation verändert. 

    def add_dots(self, count_added_dots):
        """
        Adds many dots to simulation
        """
        max_x_movement = 0
        max_y_movement = 0

        array = self.__rng.uniform(
            low=[0, 0, 0, 0, 0],
            high=[len(self.dot_types)-1, self.width, self.height, max_x_movement, max_y_movement], 
            size=(count_added_dots, 5),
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

        new_dot = np.array(
            [
                dot_type, 
                pos_x, 
                pos_y, 
                current_movement_x, 
                current_movement_y,
            ], 
            0
        )

        self.container = np.vstack([self.container, new_dot])
        print(f"{self.container.shape[0]} dots created")

    def wiggle_dots(self):
        """updates dot position of every dot per step random with the noise strength set in simulation start.
        TODO: check if this looks good in GUI. Change if it looks ugly
        """
        pos = self.container[:, 1:3]

        noise = self.__rng.normal(0, 1, (len(self.container),2))
        noise *= self.noise_strength

        pos += noise

        # no negative position values with absolute
        self.container[:, 1:3] = np.abs(pos)

        return self.container

    def move(self):
        """
        Calls interaction(). Change the x_position and y_position parameters of every dot in container using x_movement and y_movement

        """

        positions = self.container[:, 1:3]
        movement = self.container[:, 3:5]

        x = positions[:, 0]  # alle x-Koordinaten
        y = positions[:, 1]  # alle y-Koordinaten

        for current in range(len(positions)):
            within_x = np.abs(x - x[current]) < self.max_range
            within_y = np.abs(y - y[current]) < self.max_range
            nearby = within_x & within_y  # Ergibt pro Partikel True, wenn beide Abstände kleiner als max_range sind.
            # print(nearby)

            for other in np.flatnonzero(nearby):  # Durchläuft die Zeilenindizes, an denen nearby den Wert True hat.
                # print(np.flatnonzero(nearby))

                self.interaction(current, other)

        positions += movement
        movement[:] *= (1 - self.friction)

        return self.container




    def interaction(self, dot_id_1, dot_id_2):
        """
        Includes interaction matrice and compute the x_movement and y_movement within max_range per dot
        """   
        # Punkte aus Container holen
        dot_1 = self.container[dot_id_1]
        dot_2 = self.container[dot_id_2]


        x_position_dot_1 = dot_1[1]
        y_position_dot_1 = dot_1[2]
        x_position_dot_2 = dot_2[1]
        y_position_dot_2 = dot_2[2]

        # Richtungsvektor berechnen
        dx = x_position_dot_2 - x_position_dot_1
        dy = y_position_dot_2 - y_position_dot_1

        # Abstand (Länge des Vektors) berechnen
        distance = math.sqrt(dx**2 + dy**2)

        dot_1_type = int(dot_1[0])
        dot_2_type = int(dot_2[0])

        # Wert aus Interaktionsmatrix ablesen
        interaction_value = self.interaction_matrix[dot_1_type, dot_2_type]

        # Vektoren normieren
        norm_x = dx / (distance if distance else 1)
        norm_y = dy / (distance if distance else 1) 

        # Interaktionsmatrix verrechnen
        x_movement = norm_x * interaction_value
        y_movement = norm_y * interaction_value

        # Mit aktuellem x_movement und y_movement verrechnen
        self.container[dot_id_1][3] += x_movement
        self.container[dot_id_1][4] += y_movement

        # edge handling sides
        if self.container[dot_id_1][1] > self.width:
            self.container[dot_id_1][1] = self.width
            # flip movement vector?

        if self.container[dot_id_1][1] < 0:
            self.container[dot_id_1][1] = 0
            # flip movement vector?

        # edge handling ceiling/floor
        if self.container[dot_id_1][2] > self.height:
            self.container[dot_id_1][2] = self.height
            # flip movement vector?

        if self.container[dot_id_1][2] < 0:
            self.container[dot_id_1][2] = 0
            # flip movement vector?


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
interaction_matrix = np.array(
    [
        [0.5, -0.3, 0.8, 0.0],
        [-0.7, 0.2, 0.0, 0.4],
        [0.1, 0.6, -0.4, -0.2],
        [0.0, -0.5, 0.7, 0.3],
    ]
)
