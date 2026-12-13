Suggestions Version 1.0

```bash
B006 Do not use mutable data structures for argument defaults
 --> src\emergent_bees\simulation_logic.py:7:77
  |
6 | class Simulation:
7 |     def __init__(self, interaction_matrix, seed=1, dot_count=100, dot_types=[0, 1, 2, 3], noise_strength=1):
  |                                                                             ^^^^^^^^^^^^
8 |         self.interaction_matrix = interaction_matrix
9 |         self.dot_count = dot_count
  |
help: Replace with `None`; initialize within function
   |
6  | class Simulation:
   -     def __init__(self, interaction_matrix, seed=1, dot_count=100, dot_types=[0, 1, 2, 3], noise_strength=1):
7  +     def __init__(self, interaction_matrix, seed=1, dot_count=100, dot_types=None, noise_strength=1):
8  +         if dot_types is None:
9  +             dot_types = [0, 1, 2, 3]
10 |         self.interaction_matrix = interaction_matrix
   |
note: This is an unsafe fix and may change runtime behavior
```