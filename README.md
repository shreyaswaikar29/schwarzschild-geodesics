
# Schwarzschild Geodesics

## Project Overview

This project investigates the motion of massive particles and photons in Schwarzschild spacetime through the mathematical framework of General Relativity and numerical integration of geodesic equations.

Beginning with the Principle of Stationary Action, the project develops the general geodesic equation and applies it to the Schwarzschild metric to obtain the equations governing motion in curved spacetime. These equations are subsequently reformulated as a system of first-order ordinary differential equations and numerically integrated to investigate several relativistic orbital phenomena.

The project comprises four investigations:

1. **Circular Timelike Geodesics:** Construction and numerical verification of a circular orbit in Schwarzschild spacetime.
2. **Radial Perturbation of Circular Orbits:** Investigation of orbital behavior under an initial radial velocity perturbation.
3. **Photon Sphere and Orbital Instability:** Analytical determination of the circular null orbit and numerical investigation of its instability under small radial perturbations.
4. **Mercury's Perihelion Precession:** Numerical investigation of the relativistic correction to Mercury's orbital precession and comparison with the analytical prediction of General Relativity.

The project is implemented in Python using numerical integration to evolve the geodesic equations and investigate the resulting trajectories.

### Project Files

- `schwarzschild_geodesics.py`: Implements the Schwarzschild geodesic equations and the numerical framework used in the first three investigations.
- `mercury_precession.py`: Extends the framework to investigate Mercury's relativistic perihelion precession, incorporating the corresponding physical parameters, initial conditions, and numerical analysis.

## Theoretical and Computational Framework

### 1. Principle of Stationary Action and Geodesic Equation

The project begins with the Principle of Stationary Action, according to which the worldline of a freely falling massive particle extremizes the proper time along its trajectory. The action is expressed as

$$
S=-mc^2\int d\tau
$$

where $d\tau$ is the infinitesimal proper time measured along the particle's worldline and $m$ is its rest mass.

The proper time is related to the spacetime interval by

$$
ds^2=-c^2d\tau^2
$$

Using the metric tensor, the spacetime interval is expressed as

$$
ds^2=g_{\mu\nu}dx^\mu dx^\nu
$$

For a timelike worldline with metric signature $(-+++)$, this gives

$$
d\tau=\frac{1}{c}\sqrt{-g_{\mu\nu}dx^\mu dx^\nu}
$$

Introducing an affine parameter $\lambda$ along the worldline, the action can be written as

$$
S=-mc\int
\sqrt{-g_{\mu\nu}\frac{dx^\mu}{d\lambda}\frac{dx^\nu}{d\lambda}}
\,d\lambda
$$

For deriving the geodesic equations, an equivalent quadratic Lagrangian formulation can be used with an affine parameter:

$$
\mathcal{L}=\frac{1}{2}g_{\mu\nu}
\frac{dx^\mu}{d\lambda}
\frac{dx^\nu}{d\lambda}
$$

The equations of motion are obtained using the Euler–Lagrange equations

$$
\frac{d}{d\lambda}\left(\frac{\partial\mathcal{L}}{\partial\dot{x}^\mu}\right)-\frac{\partial\mathcal{L}}{\partial x^\mu}=0
$$

where $\dot{x}^\mu=dx^\mu/d\lambda$.

Applying these equations to the quadratic Lagrangian yields the general geodesic equation

$$
\boxed{
\frac{d^2x^\mu}{d\lambda^2}
+
\Gamma^\mu_{\alpha\beta}
\frac{dx^\alpha}{d\lambda}
\frac{dx^\beta}{d\lambda}
=0
}
$$

where $\Gamma^\mu_{\alpha\beta}$ are the Christoffel symbols associated with the spacetime metric.

This equation describes the motion of freely falling massive particles along timelike geodesics and photons along null geodesics.

### 2. Schwarzschild Geometry

The Schwarzschild metric describes the spacetime geometry outside a spherically symmetric, non-rotating mass. In Schwarzschild coordinates, the metric is

$$
ds^2 =
-c^2\left(1-\frac{R_s}{r}\right)dt^2
+
\frac{dr^2}{1-\frac{R_s}{r}}
+
r^2d\theta^2
+
r^2\sin^2\theta\,d\phi^2
$$

where $R_s=2GM/c^2$ is the Schwarzschild radius.

Restricting the motion to the equatorial plane, $\theta=\pi/2$, with $d\theta=0$, the metric simplifies to

$$
ds^2 =
-c^2\left(1-\frac{R_s}{r}\right)dt^2
+
\frac{dr^2}{1-\frac{R_s}{r}}
+
r^2d\phi^2
$$

The general geodesic equation is then applied to this metric to obtain three coupled second-order differential equations governing the evolution of the coordinates $t$, $r$, and $phi$.

### Geodesic Equations

The Schwarzschild line element in the equatorial plane is given by

$$
ds^2=-c^2\left(1-\frac{R_s}{r}\right)dt^2
+\frac{dr^2}{1-\frac{R_s}{r}}
+r^2d\phi^2
$$

where \(R_s=2GM/c^2\) is the Schwarzschild radius.

The general geodesic equation is

$$
\frac{d^2x^\mu}{ds^2}
+\Gamma^\mu_{\alpha\beta}
\frac{dx^\alpha}{ds}
\frac{dx^\beta}{ds}=0
$$

Substituting the Schwarzschild metric and its corresponding Christoffel symbols gives the following system:

**Time coordinate:**

$$
\frac{d^2t}{ds^2}
+\frac{R_s}{r(r-R_s)}
\frac{dt}{ds}\frac{dr}{ds}=0
$$

**Radial coordinate:**

$$
\frac{d^2r}{ds^2}
+\frac{R_sc^2(r-R_s)}{2r^3}
\left(\frac{dt}{ds}\right)^2
+\frac{R_s}{2r(R_s-r)}
\left(\frac{dr}{ds}\right)^2
+(R_s-r)\left(\frac{d\phi}{ds}\right)^2=0
$$

**Angular coordinate:**

$$
\frac{d^2\phi}{ds^2}
+\frac{2}{r}\frac{dr}{ds}\frac{d\phi}{ds}=0
$$

These equations form the mathematical foundation of the numerical investigations carried out in this project.

### First-Order Formulation

For numerical integration, the three second-order equations are reformulated as six coupled first-order ordinary differential equations by introducing the variables

$$
u=\frac{dt}{ds},\qquad
v=\frac{dr}{ds},\qquad
w=\frac{d\phi}{ds}
$$

The resulting system is

$$
\frac{dt}{ds}=u
$$

$$
\frac{dr}{ds}=v
$$

$$
\frac{d\phi}{ds}=w
$$

$$
\frac{du}{ds}=-\frac{R_suv}{r(r-R_s)}
$$

$$
\frac{dv}{ds}
=-\frac{R_sc^2(r-R_s)u^2}{2r^3}
-\frac{R_sv^2}{2r(R_s-r)}
-(R_s-r)w^2
$$

$$
\frac{dw}{ds}=-\frac{2vw}{r}
$$

The system is represented by the state vector

$$
Y=[t,r,\phi,u,v,w]
$$

and implemented in Python as a system of coupled differential equations.

### Numerical Integration

The resulting system is numerically integrated using the `solve_ivp` function from SciPy.

For a specified set of initial conditions, the numerical solver evolves the state vector over a chosen integration interval, producing the coordinate evolution and trajectory of the particle or photon in Schwarzschild spacetime.

The same underlying geodesic system is used throughout the first three investigations, with different initial conditions corresponding to the physical scenarios being studied. The Mercury perihelion precession investigation employs a dedicated implementation incorporating its orbital parameters and relativistic initial conditions.

The resulting numerical trajectories and calculated quantities are then examined in relation to the corresponding analytical predictions of General Relativity.


## Experiment 1: Circular Timelike Geodesics

### Objective

The first investigation examines the existence and numerical stability of circular orbits of massive particles in Schwarzschild spacetime. The objective is to construct a circular timelike geodesic using the derived equations of motion and verify whether the numerical integration preserves the orbital radius over the course of the trajectory.

### Mathematical Formulation

For a circular orbit, the radial coordinate remains constant:

$$
r=r_0,\qquad \frac{dr}{ds}=0,\qquad \frac{d^2r}{ds^2}=0
$$

Substituting these conditions into the radial geodesic equation gives

$$
\frac{R_sc^2(r_0-R_s)}{2r_0^3}
\left(\frac{dt}{ds}\right)^2
+(R_s-r_0)\left(\frac{d\phi}{ds}\right)^2=0
$$

which simplifies to

$$
\left(\frac{d\phi}{ds}\right)^2
=\frac{R_sc^2}{2r_0^3}
\left(\frac{dt}{ds}\right)^2
$$

The normalization condition for a massive particle is

$$
g_{\mu\nu}\frac{dx^\mu}{ds}\frac{dx^\nu}{ds}=-1
$$

For a circular orbit, this becomes

$$
-c^2\left(1-\frac{R_s}{r_0}\right)
\left(\frac{dt}{ds}\right)^2
+r_0^2\left(\frac{d\phi}{ds}\right)^2=-1
$$

Combining the radial equation with the normalization condition gives the initial coordinate derivatives

$$
u_0=\sqrt{\frac{1}{1-\frac{3R_s}{2r_0}}}
$$

and

$$
w_0=u_0\sqrt{\frac{R_sc^2}{2r_0^3}}
$$

### Initial Conditions and Numerical Setup

The numerical integration is performed using the dimensionless parameters

$$
R_s=1,\qquad c=1
$$

The initial conditions are specified as

$$
t_0=0.0
$$

$$
r_0=10.0
$$

$$
\phi_0=0.0
$$

$$
u_0=\sqrt{\frac{1}{1-\frac{3R_s}{2r_0}}}
$$

$$
v_0=0.0
$$

$$
w_0=u_0\sqrt{\frac{R_s}{2r_0^3}}
$$

The initial state vector is therefore

$$
Y_0=[t_0,r_0,\phi_0,u_0,v_0,w_0]
$$

The system is numerically integrated over the affine parameter interval

$$
0\leq s\leq1000
$$

using SciPy's `solve_ivp` numerical integration routine.

### Numerical Results

The final radial coordinate obtained from the numerical integration is

$$
r_{\mathrm{final}}
\approx9.9999999971
$$

The radial deviation from the initial orbital radius is approximately

$$
\left|r_{\mathrm{final}}-r_0\right|
\approx2.9\times10^{-9}
$$

The final angular coordinate is

$$
\phi_{\mathrm{final}}\approx24.25356\ \text{rad}
$$

corresponding to approximately 3.86 orbital revolutions.

The minimum and maximum radial coordinates recorded during the numerical integration are

$$
r_{\min}=9.99999999508919
$$

$$
r_{\max}=10.000000002375026
$$

These values indicate that the radial coordinate remains extremely close to the prescribed circular orbital radius throughout the integration.

### Interpretation

The numerical trajectory maintains an essentially constant radial coordinate throughout the integration interval. The extremely small radial deviation provides numerical verification of the constructed circular timelike geodesic under the chosen initial conditions.

This investigation establishes the baseline circular orbit against which the subsequent radial perturbation and orbital stability experiments are examined.

### Orbital Trajectory

The numerically integrated trajectory of the massive particle in Schwarzschild spacetime is shown below.

![Circular Timelike Geodesic](figures/circular_orbit.png)

**Reproducibility:** The simulation can be reproduced by running the Python script provided in the repository: [schwarzschild_geodesics.py](schwarzschild_geodesics.py).

## Experiment 2: Radial Perturbation of a Circular Timelike Orbit

### Objective

This investigation examines how a particle initially placed on a circular Schwarzschild orbit responds to a nonzero initial radial velocity.

The objective is to produce a non-circular trajectory and observe the resulting radial excursion by numerically integrating the geodesic equations with a perturbed set of initial conditions.

### Mathematical Formulation

The same Schwarzschild geodesic equations and first-order numerical system developed in the theoretical framework are used.

For the unperturbed circular orbit, the initial radial velocity is

$$
v_0=\frac{dr}{ds}=0
$$

In this experiment, a radial perturbation is introduced by assigning a nonzero initial radial velocity:

$$
v_0=0.1
$$

The remaining initial conditions are retained from the circular-orbit construction. This allows the resulting trajectory to be compared with the circular orbit investigated in Experiment 1.

### Initial Conditions and Numerical Setup

The simulation is performed using the dimensionless parameters

$$
R_s=1.0,\qquad c=1.0
$$

The initial conditions are specified as

$$
t_0=0.0
$$

$$
r_0=10.0
$$

$$
\phi_0=0.0
$$

$$
u_0=\sqrt{\frac{1}{1-\frac{3R_s}{2r_0}}}
$$

$$
v_0=0.1
$$

$$
w_0=u_0\sqrt{\frac{R_s}{2r_0^3}}
$$

The initial state vector is therefore

$$
Y_0=[t_0,r_0,\phi_0,u_0,v_0,w_0]
$$

The geodesic equations are integrated using SciPy's `solve_ivp` numerical integration routine. The run completes successfully and saves 100 trajectory points.

### Numerical Results

The numerical integration produces the following results:

| Quantity | Recorded Value |
|---|---:|
| Integration successful | True |
| Number of saved points | 100 |
| Final radial coordinate | 16.903090496296574 |
| Final angular coordinate | 16.202767133033475 rad |
| Minimum radius in sampled trajectory | 6.68319925970208 |
| Maximum radius in sampled trajectory | 19.577489959133345 |

### Interpretation

The resulting trajectory exhibits substantial radial variation compared with the initial circular orbit at r = 10 Rs.

The sampled radial coordinate ranges from approximately 6.683 Rs to 19.577 Rs, demonstrating a strong departure from circular motion.

Over the displayed integration interval, the trajectory appears to undergo bound, oscillatory radial motion.

### Orbital Trajectory

The numerically integrated trajectory of the particle under an initial radial velocity perturbation is shown below.

![Radially Perturbed Timelike Geodesic](figures/radial_perturbation.png)

**Reproducibility:** To reproduce this simulation, run [schwarzschild_geodesics.py](schwarzschild_geodesics.py) after setting the initial radial velocity to `v0 = 0.1` to introduce a radial perturbation to the circular orbit.

## Experiment 3: Photon Sphere and Orbital Instability

### Objective

This investigation examines the circular null geodesic in Schwarzschild spacetime, corresponding to the photon sphere, and studies its instability under small radial perturbations. The analytical radius of the photon sphere is derived from the geodesic equations and subsequently investigated through numerical integration.

### Analytical Determination of the Photon Sphere

For a photon travelling along a null geodesic, the spacetime interval satisfies

$$
ds^2=0
$$

Restricting the Schwarzschild metric to the equatorial plane gives

$$
-c^2\left(1-\frac{R_s}{r}\right)
\left(\frac{dt}{ds}\right)^2
+\frac{1}{1-\frac{R_s}{r}}
\left(\frac{dr}{ds}\right)^2
+r^2\left(\frac{d\phi}{ds}\right)^2=0
$$

For a circular orbit of radius \(r_0\), the radial velocity and acceleration vanish:

$$
\frac{dr}{ds}=0,
\qquad
\frac{d^2r}{ds^2}=0
$$

The radial geodesic equation then reduces to

$$
\frac{R_sc^2(r_0-R_s)}{2r_0^3}
\left(\frac{dt}{ds}\right)^2
+(R_s-r_0)\left(\frac{d\phi}{ds}\right)^2=0
$$

For \(r_0>R_s\), this yields

$$
\left(\frac{d\phi}{ds}\right)^2
=\frac{R_sc^2}{2r_0^3}
\left(\frac{dt}{ds}\right)^2
$$

Substituting this relation into the null condition gives

$$
c^2
\left(1-\frac{R_s}{r_0}\right)
=\frac{R_sc^2}{2r_0}
$$

Rearranging,

$$
r_0=\frac{3R_s}{2}
$$

Thus, the radius of the photon sphere is

$$
\boxed{r_{\mathrm{ph}}=\frac{3R_s}{2}
=\frac{3GM}{c^2}}
$$

### Numerical Investigation

The analytically determined photon sphere radius is investigated numerically by integrating the Schwarzschild geodesic equations for three initial radii: one slightly below the photon sphere, one exactly at the photon sphere, and one slightly above it.

The numerical parameters are

$$
R_s=1,\qquad c=1
$$

The initial conditions are

$$
t_0=0,\qquad
\phi_0=0,\qquad
u_0=1,\qquad
v_0=0
$$

The initial angular velocity is obtained from the null condition:

$$
w_0=\frac{u_0c}{r_0}
\sqrt{1-\frac{R_s}{r_0}}
$$

The state vector is

$$
Y_0=[t_0,r_0,\phi_0,u_0,v_0,w_0]
$$

The system is numerically integrated over the affine parameter interval \(s\in[0,20]\), using the same geodesic equations and numerical integration framework as the preceding investigations.

Three cases are considered:

- **Inward perturbation:** \(r_0=1.49R_s\)
- **Circular photon orbit:** \(r_0=1.50R_s\)
- **Outward perturbation:** \(r_0=1.51R_s\)

### Numerical Results

| Initial Radius | Final Radius | Final Angular Coordinate | Behaviour |
|---|---:|---:|---|
| \(1.49R_s\) | 1.01671 | 4.80884 rad | Inward plunge |
| \(1.50R_s\) | 1.50000 | 7.69800 rad | Circular orbit |
| \(1.51R_s\) | 3.44213 | 5.36238 rad | Outward escape |

### Interpretation

The numerical results demonstrate the instability of the circular null geodesic at the photon sphere.

At \(r_0=1.50R_s\), the photon remains on the circular orbit, in agreement with the analytically derived photon sphere radius.

A small inward perturbation causes the photon to move towards the Schwarzschild radius, while a small outward perturbation causes it to move away from the photon sphere.

This behaviour demonstrates that the circular photon orbit is an unstable equilibrium of null geodesic motion. Photons must follow precisely the circular trajectory to remain at the photon sphere, while arbitrarily small radial perturbations lead to substantially different trajectories.

### Orbital Trajectories

The numerical trajectories for the three initial conditions are shown below.

**Inward Perturbation:**

![Photon Sphere Inward Perturbation](figures/photon_sphere_inward.png)

**Circular Photon Orbit:**

![Circular Photon Sphere](figures/photon_sphere_circular.png)

**Outward Perturbation:**

![Photon Sphere Outward Perturbation](figures/photon_sphere_outward.png)

**Reproducibility:** The photon sphere simulations can be reproduced using [schwarzschild_geodesics.py](schwarzschild_geodesics.py) with the following initial conditions:

- Inward trajectory: `r0 = 1.49`
- Circular photon orbit: `r0 = 1.50`
- Outward trajectory: `r0 = 1.51`

For all three cases, set `t0 = 0.0`, `phi0 = 0.0`, `u0 = 1.0`, and `v0 = 0.0`. 

w0 = u0 * c * np.sqrt(1 - Rs/r0) / r0

s_end = 20

The photon sphere at r = 1.5 Rs represents an unstable equilibrium. Due to numerical errors accumulating during integration, even the initially circular photon trajectory may gradually deviate from the photon sphere over longer integration intervals. A shorter integration interval helps preserve the intended behaviour of the three trajectories for visualization.

All other settings remain unchanged.

## Experiment 4: Numerical Investigation of Mercury's Perihelion Precession

### Objective

One of the famous historical problems in celestial mechanics was the anomalous perihelion precession of Mercury. Although Newtonian mechanics successfully described planetary motion, the observed advancement of Mercury's perihelion contained a small residual correction that could not be fully explained by classical gravitational perturbations.

This discrepancy was eventually explained by Einstein's General Theory of Relativity, which predicts an additional perihelion advance due to the curvature of spacetime around the Sun.

The established relativistic correction for Mercury is approximately

$$
\Delta\phi_{\mathrm{GR}}
=2.875\times10^{-5}
\ \text{degrees per orbit}
$$

In this investigation, we attempt to reproduce this result numerically by integrating the Schwarzschild geodesic equations using Mercury's physical orbital parameters and initial conditions. The perihelion positions are identified from the numerical trajectory, and the angular advancement between successive revolutions is calculated and compared with the established relativistic prediction.

### Numerical Method

The Schwarzschild geodesic equations are numerically integrated using Mercury's orbital parameters.

The physical parameters used are

$$
a=5.791\times10^7\ \text{km}
$$

$$
e=0.2056
$$

$$
R_s\approx2.953\ \text{km}
$$

where \(a\) is the semi-major axis, \(e\) is the eccentricity, and \(R_s\) is the Schwarzschild radius of the Sun.

The initial radial coordinate is chosen to correspond to Mercury's perihelion distance:

$$
r_0=\frac{a(1-e)}{R_s}
$$

In the numerical implementation, this is taken as

$$
r_0=1.5576\times10^7
$$

The initial radial velocity is zero since the particle begins at perihelion:

$$
v_0=\frac{dr}{ds}=0
$$

The physical velocity at perihelion is taken to be

$$
V_p=58.98\ \text{km/s}
$$

Its dimensionless value is

$$
\beta=\frac{V_p}{c}
$$

Defining

$$
f_0=1-\frac{R_s}{r_0}
$$

the Schwarzschild metric in the equatorial plane is

$$
ds^2=-c^2f\,dt^2+\frac{dr^2}{f}+r^2d\phi^2
$$

The initial conditions are constructed using the timelike normalization condition and the local physical velocity at perihelion.

For a massive particle, the normalization condition is

$$
g_{\mu\nu}\frac{dx^\mu}{ds}\frac{dx^\nu}{ds}=-1
$$

At perihelion, the radial velocity vanishes:

$$
\frac{dr}{ds}=v_0=0
$$

Hence, the normalization condition reduces to

$$
-c^2f_0u_0^2+r_0^2w_0^2=-1
$$

where

$$
u_0=\frac{dt}{ds},
\qquad
w_0=\frac{d\phi}{ds}
$$

The physical tangential velocity measured by a local static observer in Schwarzschild spacetime is related to the coordinate derivatives by

$$
V_p=\frac{r_0w_0}{u_0\sqrt{f_0}}
$$

Using the dimensionless velocity \(\beta=V_p/c\) and \(c=1\) in the numerical implementation gives

$$
\beta=\frac{r_0w_0}{u_0\sqrt{f_0}}
$$

Rearranging,

$$
w_0=\frac{\beta u_0\sqrt{f_0}}{r_0}
$$

Substituting this relation into the timelike normalization condition,

$$
-f_0u_0^2+
r_0^2\left(\frac{\beta u_0\sqrt{f_0}}{r_0}\right)^2=-1
$$

$$
-f_0u_0^2+\beta^2f_0u_0^2=-1
$$

$$
f_0u_0^2(1-\beta^2)=1
$$

Therefore,

$$
\boxed{
u_0=\frac{1}{\sqrt{f_0(1-\beta^2)}}
}
$$

Substituting this into the expression for \(w_0\),

$$
\boxed{
w_0=\frac{\beta}{r_0\sqrt{1-\beta^2}}
}
$$

The initial state vector is consequently

$$
Y_0=[t_0,r_0,\phi_0,u_0,v_0,w_0]
$$

with

$$
t_0=0,\qquad
\phi_0=0,\qquad
v_0=0
$$

The system is numerically integrated using SciPy's `solve_ivp` over the affine parameter interval

$$
s\in[0,4\times10^{12}]
$$

with 1000 equally spaced output points and numerical tolerances

$$
\text{rtol}=10^{-12},
\qquad
\text{atol}=10^{-14}
$$

### Perihelion Detection

To calculate the relativistic advancement of Mercury's perihelion, successive perihelion passages are identified from the numerical solution.

At perihelion, the radial coordinate reaches a local minimum, and the radial velocity changes from negative to positive:

$$
\frac{dr}{ds}<0
\quad\longrightarrow\quad
\frac{dr}{ds}>0
$$

The numerical solution is examined for these sign changes. The corresponding perihelion locations are then refined using the `brentq` root-finding method applied to the radial velocity.

The angular coordinate at each identified perihelion is extracted from the numerical solution and converted into degrees.

The perihelion advance per orbit is calculated as

$$
\Delta\phi_n = \phi_{n+1} - \phi_n - 360^\circ
$$

This allows the relativistic correction to be determined directly from the numerically integrated trajectory.

### Numerical Results

The numerical integration successfully reaches the end of the specified integration interval, producing 1000 trajectory points.

The radial coordinate varies between

$$
r_{\min}=1.5576\times10^7
$$

and

$$
r_{\max}=2.36455\times10^7
$$

The final radial coordinate is

$$
r_{\mathrm{final}}=1.87428\times10^7
$$

and the final angular coordinate is

$$
\phi_{\mathrm{final}}=32.97691492\ \text{rad}
$$

The angular positions of the successive perihelia identified numerically are

| Perihelion | Angular Position (degrees) |
|---|---:|
| 1 | 360.00002875 |
| 2 | 720.00005751 |
| 3 | 1080.00008626 |
| 4 | 1440.00011502 |
| 5 | 1800.00014377 |

The corresponding perihelion advances per orbit are

$$
\Delta\phi_1=2.87531754\times10^{-5}
\ \text{degrees}
$$

$$
\Delta\phi_2=2.87542575\times10^{-5}
\ \text{degrees}
$$

$$
\Delta\phi_3=2.87549983\times10^{-5}
\ \text{degrees}
$$

$$
\Delta\phi_4=2.87551125\times10^{-5}
\ \text{degrees}
$$

The mean numerical perihelion advance is

$$
\boxed{
\Delta\phi_{\mathrm{num}}
=2.87543859\times10^{-5}
\ \text{degrees per orbit}
}
$$

The standard deviation of the calculated values is

$$
\sigma=8.91575\times10^{-10}
\ \text{degrees per orbit}
$$

### Interpretation

The numerical investigation reproduces the relativistic perihelion advancement of Mercury's orbit in Schwarzschild spacetime.

The calculated mean perihelion advance is

$$
\Delta\phi_{\mathrm{num}}
=2.87543859\times10^{-5}
\ \text{degrees per orbit}
$$

which is in close agreement with the established General Relativity prediction

$$
\Delta\phi_{\mathrm{GR}}
\approx2.875\times10^{-5}
\ \text{degrees per orbit}
$$

The numerical value differs from the rounded reference prediction by approximately \(0.0153\%\).

The resulting trajectory does not close into a fixed ellipse after each revolution. Instead, the perihelion advances slightly with each orbit, demonstrating the relativistic correction to Mercury's orbital motion.

This investigation provides a numerical reproduction of one of the classical observational consequences of General Relativity using the Schwarzschild geodesic equations.

### Orbital Trajectory

The numerically integrated trajectory of Mercury in Schwarzschild spacetime is shown below.

![Mercury's Relativistic Perihelion Precession](figures/mercury_precession.png)

**Visualization Note:** The relativistic perihelion shift is extremely small compared to the overall orbital scale and is therefore difficult to resolve clearly in the full trajectory plot.

**Reproducibility:** The simulation can be reproduced by running the provided [mercury_precession.py](mercury_precession.py) script, which implements the Schwarzschild geodesic equations with Mercury's orbital initial conditions and numerically determines successive perihelion positions to evaluate the relativistic precession.
