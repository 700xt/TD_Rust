import random

def approx_pi(nb_points: int) -> float:
    inside_circle = 0
    
    for _ in range(nb_points):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        
        if x**2 + y**2 <= 1:
            inside_circle += 1
    
    return 4 * inside_circle / nb_points

# Exemple avec 1 million de points
print("Approximation de pi :", approx_pi(1_000_000))
