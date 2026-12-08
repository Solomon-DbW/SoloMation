# Engine Power and Torque Calculations

Horsepower and torque depend on engine speed (RPM) and load. Bore, stroke, cylinder count, fuel type, and intake/exhaust specifications describe an engine, but do not by themselves determine its output. Use the formulas below with measured or explicitly estimated inputs.

## 1. Engine displacement

For bore \(B\), stroke \(S\), and cylinder count \(N\):

\[
V_d = \frac{\pi}{4} B^2 S N
\]

Use the same length unit for bore and stroke. If both are in millimeters:

- \(V_d\) in \(\text{mm}^3\) is the result of the formula.
- \(V_d\) in \(\text{cc}\) (or \(\text{cm}^3\)) = \(V_d(\text{mm}^3) / 1000\).
- \(V_d\) in liters = \(V_d(\text{cc}) / 1000\).

For cubic inches, use bore and stroke in inches; the result is in \(\text{in}^3\) (CID).

## 2. Convert torque and engine speed to power

With torque \(T\) in newton-meters and engine speed \(n\) in revolutions per minute:

\[
P_{\text{kW}} = \frac{T_{\text{Nm}} n}{9549.3}
\]

\[
P_{\text{hp}} = \frac{T_{\text{Nm}} n}{7121.0}
\]

Here, hp is mechanical horsepower. For metric horsepower (PS), use:

\[
P_{\text{PS}} = \frac{T_{\text{Nm}} n}{7023.5}
\]

Conversely, from power and RPM:

\[
T_{\text{Nm}} = \frac{9549.3 P_{\text{kW}}}{n}
               = \frac{7121.0 P_{\text{hp}}}{n}
\]

These conversions require a nonzero RPM. For power in watts, \(P = T\omega\), where \(\omega = 2\pi n/60\) radians per second. Unit conversions: \(1\ \text{hp} = 745.7\ \text{W}\), \(1\ \text{kW} = 1.3410\ \text{hp}\), and \(1\ \text{lb-ft} = 1.35582\ \text{Nm}\).

## 3. Estimate torque from brake mean effective pressure

Brake mean effective pressure (BMEP) is a way to express average useful cylinder pressure over a cycle. If BMEP is known or estimated, displacement can be used to estimate crankshaft torque:

\[
T_{\text{Nm}} = \frac{\text{BMEP}_{\text{Pa}} V_{d,\text{m}^3}}{4\pi}
\quad\text{(four-stroke)}
\]

\[
T_{\text{Nm}} = \frac{\text{BMEP}_{\text{Pa}} V_{d,\text{m}^3}}{2\pi}
\quad\text{(two-stroke)}
\]

Then use the power formula above at the RPM of interest. For displacement in liters and BMEP in bar, the equivalent formulas are:

- Four-stroke: \(T_{\text{Nm}} \approx 7.958 \times \text{BMEP}_{\text{bar}} \times V_{d,\text{L}}\).
- Two-stroke: \(T_{\text{Nm}} \approx 15.915 \times \text{BMEP}_{\text{bar}} \times V_{d,\text{L}}\).

BMEP is not provided in the current engine reference files; it must come from a measurement, a validated engine model, or a clearly stated estimate.

## 4. Estimate intake airflow from displacement

For a four-stroke engine, estimated intake volume flow is:

\[
Q_{\text{m}^3/\text{min}} =
V_{d,\text{m}^3} \frac{n}{2} \text{VE}
\]

For a two-stroke engine:

\[
Q_{\text{m}^3/\text{min}} =
V_{d,\text{m}^3} n \text{VE}
\]

VE (volumetric efficiency) is a decimal fraction: for example, 85% is \(0.85\). Convert cubic meters per minute to CFM by multiplying by 35.3147. Equivalently, for a four-stroke engine with displacement in CID:

\[
Q_{\text{CFM}} \approx \frac{\text{CID} \times n \times \text{VE}}{3456}
\]

These are volume-flow estimates at the conditions used to define VE. For mass airflow, use:

\[
\dot m_{\text{air}} = Q_{\text{m}^3/\text{s}} \rho_{\text{air}}
\]

where \(\rho_{\text{air}}\) is air density at the intake conditions. Boost pressure, intake temperature, humidity, and pressure losses affect density and airflow. The intake CFM ranges in [Intake_System.md](./Intake_System.md) do not specify RPM, VE, or test conditions, so they cannot alone determine horsepower.

For a basic estimate of dry-air density, use the ideal gas law:

\[
\rho_{\text{air}} = \frac{p_{\text{abs}}}{R_{\text{air}} T}
\]

Use absolute pressure \(p_{\text{abs}}\) in pascals, absolute temperature \(T\) in kelvins, and \(R_{\text{air}} \approx 287.05\ \text{J/(kg·K)}\). For humid air, use a moist-air density calculation or measured density.

## 5. Estimate power from fuel flow

If fuel mass flow, fuel lower heating value (LHV), and brake thermal efficiency are known:

\[
P_{\text{kW}} =
\dot m_{\text{fuel, kg/s}} \times \text{LHV}_{\text{MJ/kg}}
\times \eta_{\text{brake}} \times 1000
\]

Then calculate torque from power and RPM. Brake thermal efficiency is a decimal fraction. Fuel type alone is insufficient: LHV, fuel flow, and engine efficiency are also needed.

When converting measured air flow to fuel flow, use mass-based air-fuel ratio:

\[
\text{AFR} = \frac{\dot m_{\text{air}}}{\dot m_{\text{fuel}}}
\qquad
\dot m_{\text{fuel}} = \frac{\dot m_{\text{air}}}{\text{AFR}}
\]

AFR depends on fuel and mixture; do not assume one value for every fuel or operating condition.

If brake-specific fuel consumption (BSFC) is available instead:

\[
P_{\text{hp}} =
\frac{\text{fuel flow}_{\text{lb/hr}}}
{\text{BSFC}_{\text{lb/(hp·hr)}}}
\]

or, with BSFC in g/kWh:

\[
P_{\text{kW}} =
\frac{\text{fuel flow}_{\text{g/s}} \times 3600}
{\text{BSFC}_{\text{g/kWh}}}
\]

## What is needed for a reliable result?

- **Direct calculation:** torque and RPM measured at the same operating point. A dyno torque/RPM curve gives horsepower across the engine's speed range.
- **Displacement-based estimate:** bore, stroke, cylinder count, engine cycle, RPM, and BMEP.
- **Airflow/fuel-based estimate:** RPM, VE, intake pressure and temperature (or air density), fuel flow or air mass flow, fuel properties, mixture/air-fuel ratio as applicable, and a defensible efficiency or BSFC value.

Peak horsepower is the maximum calculated power over the RPM range; peak torque is the maximum torque over that range. They usually occur at different RPM. Specify whether the result is at the crankshaft or wheels: drivetrain losses separate the two, and require a measured or estimated drivetrain efficiency to convert between them.
