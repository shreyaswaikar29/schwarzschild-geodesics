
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
