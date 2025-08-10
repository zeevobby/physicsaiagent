import math

def apply_kinematics(u, a, t):
    v = u + a * t
    s = u * t + 0.5 * a * t**2
    return {
        "final_velocity": v,
        "displacement": s
    }

def kinetic_energy(m, v):
    return 0.5 * m * v**2
def circular_motion(radius, angular_velocity,time):
    # Calculate linear velocity
    linear_velocity = radius * angular_velocity
    # Calculate centripetal acceleration
    centripetal_acceleration = (angular_velocity ** 2) * radius

    constant_velocity = (2 * 3.147 * radius )/ time #Assuming constant linear velocity in circular motion
    return {
        "linear_velocity": linear_velocity,
        "centripetal_acceleration": centripetal_acceleration,
        "constant_velocity": constant_velocity
    }
def gravitational_force(m1, m2, r):
    G = 6.67430e-11
    return G * m1 * m2 / r**2

def ohms_law(v=None, i=None, r=None):
    if v is None:
        return i * r
    elif i is None:
        return v / r
    elif r is None:
        return v / i
    return None
