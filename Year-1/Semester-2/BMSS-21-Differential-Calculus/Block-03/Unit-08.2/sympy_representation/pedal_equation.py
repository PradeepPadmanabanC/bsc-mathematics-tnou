"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python pedal_equation.py
"""

import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

theta = sp.symbols('theta', real=True)
a, r = sp.symbols('a r', positive=True)

# ---- 1. Derive the pedal equation ----
r_th = a * sp.sqrt(sp.cos(2*theta))
dr = sp.diff(r_th, theta)

# Perpendicular distance from the pole to the tangent:
# 1/p^2 = 1/r^2 + (1/r^4) (dr/dtheta)^2
inv_p2 = sp.simplify(1/r_th**2 + dr**2/r_th**4)
p2 = sp.simplify(1/inv_p2)

# Eliminate theta using cos(2 theta) = r^2/a^2
p2_r = sp.simplify(p2.rewrite(sp.cos).subs(sp.cos(2*theta), r**2/a**2))
p_r = sp.sqrt(p2_r)
print("p^2 =", p2_r)
print("Pedal equation: a^2 p = r^3 ->", sp.simplify(a**2*p_r - r**3) == 0)

# ---- 2. Numerical functions ----
a_val = 2.0
x_th = r_th*sp.cos(theta)
y_th = r_th*sp.sin(theta)
fx = sp.lambdify((theta, a), x_th, 'numpy')
fy = sp.lambdify((theta, a), y_th, 'numpy')
fp = sp.lambdify((r, a), p_r, 'numpy')

t = np.linspace(-np.pi/4, np.pi/4, 1000)
t[0] += 1e-9          # avoid tiny negative values of cos(2t) at the ends
t[-1] -= 1e-9
x, y = fx(t, a_val), fy(t, a_val)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# ---- 3. The curve (both loops) ----
ax1.plot(x, y, 'b', label=r'$r^2=a^2\cos 2\theta$')
ax1.plot(-x, -y, 'b')

# A sample point, its tangent, and the perpendicular p from the pole
t0 = np.pi/10
P = np.array([fx(t0, a_val), fy(t0, a_val)])
T = np.array([float(sp.diff(x_th, theta).subs({theta: t0, a: a_val})),
              float(sp.diff(y_th, theta).subs({theta: t0, a: a_val}))])
T /= np.linalg.norm(T)
F = P - np.dot(P, T)*T            # foot of the perpendicular

d = P - F                         # runs along the tangent
line = np.array([F - 0.3*d, P + 0.3*d])
ax1.plot(line[:, 0], line[:, 1], 'g', label='tangent')
ax1.plot([0, P[0]], [0, P[1]], 'k--', label='r')
ax1.plot([0, F[0]], [0, F[1]], 'r', label='p')
ax1.plot(*P, 'ko')
ax1.plot(*F, 'ro')
ax1.set_title('Lemniscate of Bernoulli')
ax1.set_aspect('equal')
ax1.grid(True)
ax1.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=4)

# ---- 4. The pedal equation in the (r, p) plane ----
rv = np.linspace(0, a_val, 500)
ax2.plot(rv, fp(rv, a_val), 'r', label=r'$p=r^3/a^2$')
ax2.plot(np.linalg.norm(P), np.linalg.norm(F), 'ko', label='sample point')
ax2.set_xlabel('r')
ax2.set_ylabel('p')
ax2.set_title('Pedal equation')
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.show()