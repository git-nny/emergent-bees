from vispy import app, scene
import simulation_logic as d
import numpy as np
from vispy.color import ColorArray


class GUI:
    """ Wrapper Class for Visual Interface of Simulation

    # TODO: Move variables to config file for easier theming
    # TODO setting automatic heigth and width to monitor ratio
    # TODO change camera type so user can't scroll outside of bounds (or add limitation?)
    # TODO change color (and symbol?) according to class
    # TODO: Does not fully wrap the interface with dot interaction YET.

    Enjoy the dot swarm!
    """

    def __init__(self):
        app.use_app("pyside6")

        self.dot_colors = ColorArray([
            "#f06449",
            "#60a5fa",
            "#77cb83",
            "#f3ce63"
        ]).rgba
        self.bg_col = "#36382e"

        # creates and shows canvas object 
        self.canvas = (scene.SceneCanvas(
                title="Emergent-Bees", 
                size=(600, 600), 
                bgcolor=self.bg_col, 
                show=True)
                )
        
        # set up camera
        view = self.canvas.central_widget.add_view()
        view.camera = scene.cameras.PanZoomCamera() 
        view.camera.set_range(x=(0, 600), y=(0, 600))

        # get starting points points
        self.simulation = d.Simulation(d.interaction_matrix, dot_count=500)
        start_position = np.hstack(np.hsplit(self.simulation.container, 5)[1:3])

        # adds an initial set of dots
        dot_types = self.simulation.container[:, 0].astype(int)
        colors = self.dot_colors[dot_types]

        self.visual = scene.visuals.Markers(
            pos=start_position,
            size=10,
            edge_color=colors,
            face_color=colors,
            spherical=True,
            scaling=True,
        )
        self.visual.parent = view.scene

        self.timer = app.Timer(
            interval= 1/100, 
            connect=self.on_draw, 
            iterations=-1, 
            start=True
        ) #framerate, function, iterations, 

        self.timer.start()

    # animation loop -> refraws canvas every tick
    def on_draw(self, event):

        # Zufallsbewegung durchführen
        self.simulation.wiggle_dots()

        # Interaktionen und Bewegung berechnen
        new_positions = self.simulation.move()

        # Positionen auslesen
        positions = new_positions[:, 1:3]

        # Punkttypen auslesen
        dot_types = new_positions[:, 0].astype(int)

        # Farben zuordnen
        colors = self.dot_colors[dot_types]

        # Punkte darstellen
        self.visual.set_data(
            pos=positions,
            size=10,
            edge_color=colors,
            face_color=colors,
        )

        self.canvas.update()


if __name__ == "__main__":
    # vis = GUI()
    # app.run()
    pass