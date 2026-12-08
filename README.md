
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

The project begins with the Principle of Stationary Action, from which the general geodesic equation is derived using the Euler–Lagrange equations. This equation describes the motion of freely falling particles and photons along geodesics in curved spacetime.

The Schwarzschild metric is then introduced to describe the spacetime geometry outside a spherically symmetric, non-rotating mass. Restricting the motion to the equatorial plane, the general geodesic equation is applied to the metric to obtain three coupled second-order differential equations governing the evolution of the coordinates \(t\), \(r\), and \(\phi\).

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
\frac{c^2}{2}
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
