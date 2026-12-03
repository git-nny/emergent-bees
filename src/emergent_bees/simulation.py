import dot_types as d
import numpy as np
from vispy import app, scene


app.use_app("pyside6") # Uses Pyside 6 (for GUI?)

# GLOBAL VARIABLES -> could be moved to config file for easier changing 
# #TODO
#TODO setting automatic heigth and width to monitor ratio

DOT_COLORS = ["#f06449", "#5bc3eb", "#ede6e3", "#dadad9"] # TODO To theme config
BG_COL = "#36382e"


# creates and shows canvas object 
canvas = (scene.SceneCanvas(
    title="Emergent-Bees", 
    size=(600, 600), 
    bgcolor=BG_COL, 
    show=True)
    )

# set up camera
view = canvas.central_widget.add_view()
view.camera = scene.cameras.PanZoomCamera() # TODO change to a static camera?
view.camera.set_range(x=(0, 600), y=(0, 600))

# get starting points points
simulation = d.Simulation(dot_count=42)
start_position = np.hstack(np.hsplit(simulation.container, 5)[1:3])

visual = scene.visuals.Markers(
    pos=start_position,  # postion
    size=10,
    edge_color=DOT_COLORS[0],
    face_color=DOT_COLORS[0], # TODO change color (and symbol?) according to class
    spherical=True,
    scaling=True,
)
visual.parent = view.scene


@canvas.events.draw.connect
def on_draw(event):
    new_positions = simulation.wiggle_dots() # might be very inefficient with the slicing, but works for now
    visual.set_data(np.hstack(np.hsplit(new_positions, 5)[1:3]))
    # simulation.wiggle_dots()
    # if not visual.animate_layout():
    canvas.update()

timer = app.timer.Timer(interval= 1/30, connect=on_draw, iterations=-1, start=True) #framerate, function, iterations, 
timer.start()

if __name__ == "__main__":
    app.run()