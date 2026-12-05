from vispy import app, scene
import simulation_logic as d
import numpy as np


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

        self.dot_colors = "#f06449"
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
        self.simulation = d.Simulation(d.interaction_matrix, dot_count=150)
        start_position = np.hstack(np.hsplit(self.simulation.container, 5)[1:3])

        # adds an initial set of dots
        self.visual = scene.visuals.Markers(
            pos=start_position,  
            size=10,
            edge_color=self.dot_colors,
            face_color=self.dot_colors, 
            spherical=True,
            scaling=True,
        )
        self.visual.parent = view.scene

        self.timer = app.Timer(interval= 1/30, connect=self.on_draw, iterations=-1, start=True) #framerate, function, iterations, 
        self.timer.start()

    # animation loop -> refraws canvas every tick
    def on_draw(self, event):
        new_positions = self.simulation.wiggle_dots()
        # might be very inefficient with the slicing, but works for now


        self.visual.set_data(
            pos=np.hstack(np.hsplit(new_positions, 5)[1:3]),
            size=10,
            edge_color=self.dot_colors,
            face_color=self.dot_colors,
        )
        self.canvas.update()
        
        new_positions = self.simulation.move()

        self.visual.set_data(
                    pos=np.hstack(np.hsplit(new_positions, 5)[1:3]),
                    size=10,
                    edge_color=self.dot_colors,
                    face_color=self.dot_colors,
        )
        self.canvas.update()


if __name__ == "__main__":
    # vis = GUI()
    # app.run()
    pass