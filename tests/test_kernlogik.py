import numpy as np
import pytest

from emergent_bees.simulation_logic import Simulation, interaction_matrix


# mit fixture auch eine einser interactions-Matrix erstellen, sobald wir für die Interactionsmatrix einen Funktion haben
@pytest.fixture
def empty_sim():
    return Simulation(interaction_matrix=interaction_matrix, dot_count=0)
@pytest.fixture
def standard_sim():
    return Simulation(interaction_matrix=interaction_matrix)

"""
Initialisierung
    
1.
"""  
@pytest.mark.parametrize("dot_count, expected_shape",[
        (0, (0,5)),
        (1, (1,5)),
        (1250, (1250,5))
])
def test_container_shape(dot_count, expected_shape):
    sim = Simulation(interaction_matrix=interaction_matrix, dot_count=dot_count)

    assert sim.container.shape == expected_shape

def test_container_default_shape():
    sim = Simulation(interaction_matrix=interaction_matrix)

    assert sim.container.shape == (100,5)

"""  
2.
"""  
@pytest.mark.parametrize("width, height",[
        (500, 600),
        (600, 500)
])
def test_position_start(width, height, empty_sim):
    empty_sim.width = width
    empty_sim.height = height

    empty_sim.add_dots(100)

    assert np.all(empty_sim.container[:, 1] < empty_sim.width)
    assert np.all(empty_sim.container[:, 1] >= 0)
    assert np.all(empty_sim.container[:, 2] < empty_sim.height)
    assert np.all(empty_sim.container[:, 2] >= 0)

def test_movement_start(standard_sim):
    assert np.all(standard_sim.container[:, 3:5] == 0)

"""  
3.
"""      
@pytest.mark.xfail(reason="Known Issue #55", strict=True)
def test_types_are_integer(standard_sim):
    assert np.all(np.round(standard_sim.container[:, 0]) == standard_sim.container[:, 0])

@pytest.mark.xfail(reason="Known Issue #56", strict=True)
def test_all_types_covered(standard_sim):
    standard_sim.add_dots(4)
    
    assert np.all(standard_sim.container[:, 0] <= max(standard_sim.dot_types))
    assert np.all(standard_sim.container[:, 0] >= min(standard_sim.dot_types))
    assert np.array_equal(np.unique(standard_sim.container[:, 0]), np.array(standard_sim.dot_types))

"""  
4.
"""   

@pytest.mark.parametrize("seed1, seed2, expected_result", [
    (42, 42, True),
    (42, 1, False)
])
def test_seed(seed1, seed2, expected_result):
    sim1 = Simulation(interaction_matrix=interaction_matrix, seed=seed1)
    sim2 = Simulation(interaction_matrix=interaction_matrix, seed=seed2)
    assert np.array_equal(sim1.container, sim2.container) == expected_result


"""
Konfiguration
    
5.
"""  
t_matrices = [np.ones((1,1)),
    np.ones((10,10)),
    np.ones((4,5)),
    np.ones((5,4)),
    list(range(16))]
@pytest.mark.parametrize("matrix",t_matrices)
@pytest.mark.xfail(reason="Known Issue #62", strict=True)
def test_validation_interactionmatrix_init(matrix):
    with pytest.raises(ValueError):
        Simulation(interaction_matrix=matrix)


@pytest.mark.parametrize("matrix",t_matrices)
@pytest.mark.xfail(reason="Known Issue #62", strict=True)
def test_validation_interactionmatrix_update(standard_sim, matrix):
    with pytest.raises(ValueError):
        standard_sim.update_interaction_matrix(matrix)

"""  
6.
""" 


"""
Simulationsschritt
    
7a.
"""


"""  
7b.
""" 

"""  
8.
"""

"""  
9.
""" 
@pytest.mark.xfail(reason="Known Issue #65", strict=True)
@pytest.mark.parametrize("dot_2_pos_x, dot_2_pos_y, position_unchanged",[
    (100,110,False),
    (125,125,True),
    (100,131,True)
])
def test_no_out_of_range_interaction(dot_2_pos_x, dot_2_pos_y, position_unchanged):
    interaction_matrix = np.ones((4,4))
    sim = Simulation(interaction_matrix=interaction_matrix, dot_count=0)

    sim.add_dot(0,100,100,0,0)
    sim.add_dot(0,dot_2_pos_x,dot_2_pos_y,0,0)
    pos = sim.container[:,1:3].copy()

    sim.move()
    assert np.array_equal(sim.container[:,1:3], pos) == position_unchanged 
    

"""  
10.
""" 
def test_interaction_stays_finite():
    sim = Simulation(interaction_matrix=interaction_matrix, dot_count=1)

    sim.move()
    assert np.all(np.isfinite(sim.container))

"""  
11.
""" 
@pytest.mark.parametrize("friction, after_friction_movement",[
    (0, np.array([10,-4])),
    (0.75, np.array([2.5,-1])),
    (1, np.array([0,0]))
])
def test_friction(friction, after_friction_movement):
    sim = Simulation(interaction_matrix=interaction_matrix, dot_count=0)

    sim.friction = friction
    sim.add_dot(0,100,100,10,-4)

    sim.move()

    assert np.all(sim.container[:,1:3] == np.array([110,96]))
    assert np.all(sim.container[:,3:5] == after_friction_movement)

"""  
12.
"""
@pytest.mark.parametrize("noise_strength, equals",[
    (0, True),
    (10, False)
])
def test_noise_single_sim(noise_strength, equals):
    sim = Simulation(interaction_matrix=interaction_matrix, dot_count=1, seed=42, noise_strength=noise_strength)
    old_pos = sim.container[:,1:3].copy()

    sim.wiggle_dots()
    new_pos = sim.container[:,1:3]

    assert np.array_equal(old_pos, new_pos) == equals

def test_noise_two_sim():
    sim1 = Simulation(interaction_matrix=interaction_matrix, dot_count=0, seed=42, noise_strength=10)
    sim2 = Simulation(interaction_matrix=interaction_matrix, dot_count=0, seed=42, noise_strength=10)
    sim1.add_dot(0,100,100,0,0)
    sim2.add_dot(0,100,100,0,0)

    sim1.wiggle_dots()
    sim2.wiggle_dots()

    assert np.array_equal(sim1.container[:,1:3], sim2.container[:,1:3])

"""  
13.
"""
@pytest.mark.xfail(reason="Known Issue #14", strict=True)
@pytest.mark.parametrize("x_pos, y_pos, x_movement, y_movement, after_move_result",[
    (598, 300, 5, 2, np.array([597, 302, -5, 2])),
    (2, 300, -5, 2, np.array([3, 302, 5, 2])),
    (598, 598, 5, 5, np.array([597, 597, -5, -5])),
    (2, 2, -5, -5, np.array([3, 3, 5, 5])),
    (300, 2, 2, -5, np.array([302, 3, 2, 5])),
    (300, 598, 2, 5, np.array([302, 597, 2, -5])),
    (300, 300, 5, 5, np.array([305, 305, 5, 5]))
])
def test_hard_reflexion(x_pos, y_pos, x_movement, y_movement, after_move_result):
    sim = Simulation(interaction_matrix=interaction_matrix, dot_count=0)
    sim.width = 600
    sim.height = 600
    sim.friction = 0

    sim.add_dot(0, x_pos, y_pos, x_movement, y_movement)
    sim.move()

    assert np.array_equal(sim.container[0,1:5], after_move_result)