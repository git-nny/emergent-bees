import pytest
import numpy as np

from emergent_bees.simulation_logic import (
    Simulation,
    interaction_matrix
)

'''Create DOT-World Testing'''

def test_dot_creation():
    pass


'''Dot Wiggle Testing'''
# @pytest.mark.parametrize
def test_noise():
    
    # Simulation immer mit seed=42, damit die Zahlen reproduzierbar sind
    '''--- Test with noise_strength default = 1'''
    simulation1 = Simulation(seed = 42)
    simulation1.add_dot(1, 5, 3, 4, 5)
    
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, (len(simulation1.dots),2))

    old_pos = simulation1.dots[:, 1:3].copy()
    new_pos = simulation1.wiggle_dots()[:,1:3]

    assert new_pos[0,0] == np.abs((old_pos + np.round(noise*1).astype(int))[0,0])
    assert new_pos[0,1] == np.abs((old_pos + np.round(noise*1).astype(int))[0,1])

    '''--- Test with noise_strength = 10'''
    simulation2 = Simulation(seed = 42, noise = 10)
    simulation2.add_dot(1, 5, 3, 4, 5)
    
    rng = np.random.default_rng(42)
    noise = rng.normal(0, 1, (len(simulation2.dots),2))

    old_pos = simulation2.dots[:, 1:3].copy()
    new_pos = simulation2.wiggle_dots()[:,1:3]

    assert new_pos[0,0] == np.abs((old_pos + np.round(noise*10).astype(int))[0,0])
    assert new_pos[0,1] == np.abs((old_pos + np.round(noise*10).astype(int))[0,1])    
