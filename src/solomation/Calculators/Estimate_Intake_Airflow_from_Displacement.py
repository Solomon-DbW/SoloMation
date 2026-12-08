def fourStrokeAirflow(engineDisplacement_mm, rpm, volumetricEfficiency):
    return engineDisplacement_mm * (rpm / 2) * volumetricEfficiency

def twoStrokeAirflow(engineDisplacement_mm, rpm, volumetricEfficiency):
    return engineDisplacement_mm * rpm * volumetricEfficiency

def estimatedIntakeAirflow_QCFM(engineDisplacement_cubicInches, rpm, volumetricEfficiency):
    return (engineDisplacement_cubicInches * rpm * volumetricEfficiency) / 3456

def massAirflow(volumetricAirflow, airDensityAtIntakeConditions):
    return volumetricAirflow * airDensityAtIntakeConditions