import numpy as np

def engineDisplacement_mm(bore, stroke, cylinderCount):
    return 0.25 * np.pi * (bore)**2 * stroke * cylinderCount

def engineDisplacement_cc(bore, stroke, cylinderCount):
    return engineDisplacement_mm(bore, stroke, cylinderCount) / 1000

def engineDisplacement_litres(bore, stroke, cylinderCount):
    return engineDisplacement_cc(bore, stroke, cylinderCount) / 1000
