import sympy as sp
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
from scipy.signal import find_peaks
from scipy.optimize import brentq

# ============================================================
# SCHWARZSCHILD GEODESICS
# ============================================================

"""
GENERAL GEODESIC EQUATION

d²x^mu/ds² + Gamma^mu_alpha_beta *
(dx^alpha/ds)(dx^beta/ds) = 0

Here:
x^mu       : spacetime coordinates
s          : parameter along the geodesic
Gamma      : Christoffel symbols (connection coefficients)
g_mu_nu    : covariant metric tensor
g^mu_nu    : contravariant metric tensor (inverse metric)
"""

# ============================================================
# 1. COORDINATES AND CONSTANTS
# ============================================================

t, r, phi = sp.symbols('t r phi')
Rs, c = sp.symbols('Rs c', positive=True)

coordinates = [t, r, phi]

# ============================================================
# 2. SCHWARZSCHILD METRIC TENSOR
# ============================================================

f = 1 - Rs/r

g = sp.Matrix([
    [-c**2 * f,  0,       0],
    [0,          1/f,     0],
    [0,          0,       r**2]
])

print("Schwarzschild Metric:")
sp.pprint(g)

# ============================================================
# 3. INVERSE METRIC TENSOR
# ============================================================

g_inv = g.inv()

print("Inverse Schwarzschild Metric:")
sp.pprint(g_inv)

# ============================================================
# 4. CALCULATE CHRISTOFFEL SYMBOLS
# ============================================================

n = len(coordinates)

Gamma = sp.MutableDenseNDimArray.zeros(n, n, n)

for mu in range(n):
    for alpha in range(n):
        for beta in range(n):

            summation = 0

            for nu in range(n):

                term = (
                    sp.diff(g[nu, beta], coordinates[alpha])
                    + sp.diff(g[nu, alpha], coordinates[beta])
                    - sp.diff(g[alpha, beta], coordinates[nu])
                )

                summation += g_inv[mu, nu] * term

            Gamma[mu, alpha, beta] = sp.simplify(summation / 2)

print("\nNon-zero Christoffel Symbols:\n")

for mu in range(n):
    for alpha in range(n):
        for beta in range(n):

            if Gamma[mu, alpha, beta] != 0:
                print(
                    f"Gamma^{mu}_{alpha}{beta} =",
                    Gamma[mu, alpha, beta]
                )

# ============================================================
# 5. CONSTRUCT GEODESIC EQUATIONS
# ============================================================

# Define first derivatives of all coordinates with respect to s

velocities = [
    sp.Symbol('dt_ds'),
    sp.Symbol('dr_ds'),
    sp.Symbol('dphi_ds')
]

# Define second derivatives of all coordinates with respect to s

accelerations = [
    sp.Symbol('d2t_ds2'),
    sp.Symbol('d2r_ds2'),
    sp.Symbol('d2phi_ds2')
]

# Calculate the geodesic equations

geodesic_equations = []

for mu in range(n):

    rhs = 0

    for alpha in range(n):
        for beta in range(n):

            rhs += (
                Gamma[mu, alpha, beta]
                * velocities[alpha]
                * velocities[beta]
            )

    equation = accelerations[mu] + sp.simplify(rhs)

    geodesic_equations.append(sp.simplify(equation))

# ============================================================
# 6. DISPLAY GEODESIC EQUATIONS
# ============================================================

print("\nGEODESIC EQUATIONS\n")

for mu in range(n):
    print(f"\nEquation for coordinate {coordinates[mu]}:")
    print(sp.sstr(geodesic_equations[mu]))

# ============================================================
# 7. FIRST-ORDER GEODESIC SYSTEM
# ============================================================

# State vector:
# Y = [t, r, phi, u, v, w]
#
# u = dt/ds
# v = dr/ds
# w = dphi/ds

def geodesic_rhs(s, Y):

    t, r, phi, u, v, w = Y

    dt_ds = u
    dr_ds = v
    dphi_ds = w

    du_ds = -Rs * u * v / (r * (r - Rs))

    dv_ds = (
        -Rs * c**2 * (r - Rs) * u**2 / (2 * r**3)
        -Rs * v**2 / (2 * r * (Rs - r))
        -(Rs - r) * w**2
    )

    dw_ds = -2 * v * w / r

    return [dt_ds, dr_ds, dphi_ds, du_ds, dv_ds, dw_ds]

# ============================================================
# 8. NUMERICAL INTEGRATION
# ============================================================

Rs = 1.0
c = 1.0

# Initial conditions

t0 = 0.0
r0 = 1.5576e7
phi0 = 0.0

beta1 = 58.98 / 299792.458
f0 = 1 - Rs/r0


u0 = 1 / np.sqrt(f0 * (1 - beta1**2))
v0 = 0.0
w0 = beta1 / (r0 * np.sqrt(1 - beta1**2))

Y0 = [t0, r0, phi0, u0, v0, w0]

# Integration range

s_start = 0.0
s_end = 4.0e12

# Numerical solution

# Desired 100 equally spaced output points
s_values = np.linspace(s_start, s_end, 1000)

solution = solve_ivp(
    geodesic_rhs,
    (s_start, s_end),
    Y0,
    t_eval=s_values,
    rtol=1e-12,
    atol=1e-14,
    dense_output=True
)

print("\nIntegration successful:", solution.success)
print("Solver message:", solution.message)
print("Number of integration points:", len(solution.t))

# ============================================================
# 9. EXTRACT THE NUMERICAL TRAJECTORY
# ============================================================

t_values = solution.y[0]
r_values = solution.y[1]
phi_values = solution.y[2]

print("\nFinal radial coordinate:", r_values[-1])
print("Final angular coordinate:", phi_values[-1])
print("Total trajectory points:", len(r_values))

# ============================================================
# 10. ANIMATE THE PARTICLE TRAJECTORY
# ============================================================

fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})

# Set the radial viewing range
ax.set_ylim(0, max(r_values) * 1.1)

# Draw the event horizon
theta_circle = np.linspace(0, 2*np.pi, 200)

ax.plot(
    theta_circle,
    np.full_like(theta_circle, Rs),
    color='black',
    label='Event Horizon'
)

# Create the particle
particle, = ax.plot([], [], 'ro', markersize=8)

# Create the trajectory trail
trail, = ax.plot([], [], 'r-', linewidth=1.5)

ax.set_title("Particle Motion in Schwarzschild Spacetime")
ax.legend(loc='upper right')


# Function to update the animation frame
def update(i):

    # Particle position at integration point i
    particle.set_data([phi_values[i]], [r_values[i]])

    # Trail showing the path travelled so far
    trail.set_data(phi_values[:i+1], r_values[:i+1])

    return particle, trail


# Create animation
ani = FuncAnimation(
    fig,
    update,
    frames=len(r_values),
    interval=50,
    blit=False
)

plt.show()

print("Minimum radius:", np.min(r_values))
print("Maximum radius:", np.max(r_values))

v_values = solution.y[4]

perihelion_s = []

for i in range(len(v_values) - 1):

    if v_values[i] < 0 and v_values[i + 1] >= 0:

        s_peri = brentq(
            lambda s: solution.sol(s)[4],
            s_values[i],
            s_values[i + 1]
        )

        perihelion_s.append(s_peri)

perihelion_phi = np.array([
    solution.sol(s)[2] for s in perihelion_s
])

perihelion_phi_deg = np.degrees(perihelion_phi)

print("Perihelion angular positions (degrees):")
print(perihelion_phi_deg)

precession = np.diff(perihelion_phi_deg) - 360

mean_precession = np.mean(precession)
std_precession = np.std(precession, ddof=1)

print("Precession per orbit:", precession)
print("Mean:", mean_precession)
print("Standard deviation:", std_precession)