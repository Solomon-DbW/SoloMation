import numpy as np

def torque_four_stroke(BMEP, engine_displacement):
    return (BMEP * engine_displacement) / (4 * np.pi)

def torque_two_stroke(BMEP, engine_displacement):
    return (BMEP * engine_displacement) / (2 * np.pi)

def BMEP_Pa(torque, engine_displacement):
    return (4 * np.pi * torque) / engine_displacement

def BMEP_Bar(torque, engine_displacement):
    return BMEP_Pa(torque, engine_displacement) / 100,000