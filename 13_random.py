"""Random: generating pseudo-random values.
Use case: simulations, sampling and simple games.
Built into Python; no installation needed.
"""
import random

random.seed(7)  # Fixed seed makes this example reproducible.
print("Random integer from 1 to 10:", random.randint(1, 10))
print("Random choice:", random.choice(["Python", "AI", "Data Science"]))
print("Sample of 3:", random.sample(range(1, 11), 3))
