import numpy as np

# 1 hp = 745.7 W
# 1 kW = 1.3410 hp
# 1 lb-ft = 1.35582 Nm

def radians_per_second(rpm):
    return (2 * np.pi * rpm) / 60

def power_kw(torque_Nm, rpm):
    return (torque_Nm * rpm) / 9549.3

def power_hp(torque_Nm, rpm):
    return (torque_Nm * rpm) / 7121.0

def power_ps(torque_Nm, rpm):
    return (torque_Nm * rpm) / 7023.5

def power_watts(torque_Nm, rpm):
    return torque_Nm * radians_per_second(rpm)

def torque_from_kw(power_kw, rpm):
    return (9549.3 * power_kw) / rpm

def torque_from_hp(power_hp, rpm):
    return (7121.0 * power_hp) / rpm