# Engine Intake System

---

For horsepower and torque equations, required inputs, and airflow conversions, see [Power and Torque Calculations](./Power_and_Torque_Calculations.md).

### Minimum Intake Airflow
+ 100 CFM (Mitsubushi Mirage)

### Maximum Intake Airflow
+ 1000+ CFM (Hennessey Venom F5)

### Throttle response and tuning

Throttle position and calibration affect airflow, mixture, and combustion; their effect on output must be measured or modeled at a specified RPM and load.

### Air Density

For a basic dry-air estimate, \(\rho = p_{\text{abs}}/(R_{\text{air}}T)\), where pressure is absolute, temperature is in kelvins, and \(R_{\text{air}} \approx 287.05\ \text{J/(kg·K)}\). Use manifold conditions for engine airflow estimates.

### Pressure losses and restriction

Pressure losses through the intake reduce manifold pressure and available air mass. Measure manifold pressure after the restrictions when estimating engine airflow; boost gauge pressure alone is not absolute pressure.

### Volumetric efficiency

Volumetric efficiency (VE) is the ratio of actual air inducted to the theoretical swept volume over the same period. Express it as a decimal in airflow calculations (for example, 85% = 0.85). VE varies with RPM and engine setup; forced-induction engines can exceed 100%.

### Turbocharging

An exhaust-driven compressor raises intake pressure and air density. Compressor pressure ratio is \(P_{\text{out,abs}}/P_{\text{in,abs}}\); use absolute pressures, not gauge pressures. Pressure ratio alone does not determine engine power.

### Supercharging

A mechanically driven compressor raises intake pressure and air density. As with turbocharging, engine output still depends on airflow, RPM, mixture, and efficiency.