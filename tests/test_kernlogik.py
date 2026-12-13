import numpy as np
import pytest

from emergent_bees.simulation_logic import Simulation, interaction_matrix

"""
Tests für die Kernlogik nach TEST_PLAN.md

Initialisierung
"""  
@pytest.fixture
def empty_sim():
    return Simulation(interaction_matrix=interaction_matrix, dot_count=0)
@pytest.fixture
def standard_sim():
    return Simulation(interaction_matrix=interaction_matrix)

"""      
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

def test_types_are_integer(standard_sim):
    assert np.all(np.round(standard_sim.container[:, 0]) == standard_sim.container[:, 0])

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


