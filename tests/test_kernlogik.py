import numpy as np
import pytest

from emergent_bees.simulation_logic import Simulation, interaction_matrix

"""
Tests für die Kernlogik nach TEST_PLAN.md

Partikel Allgemein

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
