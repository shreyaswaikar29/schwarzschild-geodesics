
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
