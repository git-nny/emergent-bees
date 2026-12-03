import dot_types as d
import numpy as np
from vispy import app, scene
import sys # TODO what does this do?

app.use_app("pyside6") # Uses Pyside 6 (for GUI?)
DOT_COLORS = ["#f06449", "#5bc3eb", "#ede6e3", "#dadad9"] # TODO To theme config
BG_COL = "#36382e"

#TODO setting automatic heigth and width to monitor ratio
#TODO set theme variables via config file for easy changes

# creates and shows canvas object 
canvas = (scene.SceneCanvas(
    title="Emergent-Bees", 
    size=(600, 600), 
    bgcolor=BG_COL, 
    show=True)
    )

# set up camera
view = canvas.central_widget.add_view()
view.camera = scene.cameras.PanZoomCamera() # TODO change to static camera?
view.camera.set_range(x=(0, 256), y=(0, 256))

# get starting points points
simulation = d.Simulation(dot_count=42)
start_position = np.hstack(np.hsplit(simulation.container, 5)[1:3])

visual = scene.visuals.Markers(
    pos=start_position,  # postion
    size=10,
    face_color=DOT_COLORS[0], # TODO change color (and symbol?) according to class
    scaling=True,
    spherical=True # Retro!
)
visual.parent = view.scene

# @canvas.events.draw.connect
# def on_draw(event):
#     if not visual.animate_layout():
#         canvas.update()

if __name__ == "__main__":
    app.run()