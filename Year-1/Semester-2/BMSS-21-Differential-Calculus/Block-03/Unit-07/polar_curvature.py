"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python polar_curvature.py
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# ---------- Symbolic part ----------
theta, a = sp.symbols('theta a', positive=True)
r = a*(1 + sp.cos(theta))

r1 = sp.diff(r, theta)
r2 = sp.diff(r, theta, 2)

rho = (r**2 + r1**2)**sp.Rational(3, 2) / (r**2 + 2*r1**2 - r*r2)
rho = sp.simplify(rho)

# Check against (2/3)*sqrt(2*a*r), valid for theta in (0, 2*pi) where 1+cos(theta) >= 0
claimed = sp.Rational(2, 3)*sp.sqrt(2*a*r)
print("rho(theta)        =", rho)
print("difference (0 = OK):", sp.simplify(rho - claimed))
print("numeric check at theta=1, a=1:",
      sp.N(rho.subs({theta: 1, a: 1})), sp.N(claimed.subs({theta: 1, a: 1})))

# ---------- Cartesian parametrization (for centre of curvature) ----------
x = r*sp.cos(theta)
y = r*sp.sin(theta)
xp, yp = sp.diff(x, theta), sp.diff(y, theta)
xpp, ypp = sp.diff(x, theta, 2), sp.diff(y, theta, 2)

den = xp*ypp - yp*xpp
cx = x - yp*(xp**2 + yp**2)/den     # centre of curvature
cy = y + xp*(xp**2 + yp**2)/den

# ---------- Numeric / plotting part ----------
a_val = 1.0
th0 = 2*np.pi/3          # point where we want the radius of curvature

f_x  = sp.lambdify(theta, x.subs(a, a_val), 'numpy')
f_y  = sp.lambdify(theta, y.subs(a, a_val), 'numpy')
f_cx = sp.lambdify(theta, cx.subs(a, a_val), 'numpy')
f_cy = sp.lambdify(theta, cy.subs(a, a_val), 'numpy')
f_rho = sp.lambdify(theta, rho.subs(a, a_val), 'numpy')

t = np.linspace(0, 2*np.pi, 800)
px, py = f_x(th0), f_y(th0)
Cx, Cy = f_cx(th0), f_cy(th0)
R = float(f_rho(th0))

fig, ax = plt.subplots(figsize=(7, 6))
ax.plot(f_x(t), f_y(t), 'b', label=r'$r=a(1+\cos\theta)$')

# circle of curvature
phi = np.linspace(0, 2*np.pi, 400)
ax.plot(Cx + R*np.cos(phi), Cy + R*np.sin(phi), 'r--', label='circle of curvature')

# radius segment: point -> centre
ax.plot([px, Cx], [py, Cy], 'g-', lw=2, label=fr'$\rho = {R:.3f}$')
ax.plot(px, py, 'ko')
ax.plot(Cx, Cy, 'r*', ms=10)
ax.annotate(fr'$(r,\theta)$, $\theta={th0:.2f}$', (px, py),
            textcoords='offset points', xytext=(8, 8))

ax.set_aspect('equal')
ax.grid(alpha=0.3)
ax.legend()
ax.set_title(f'Cardioid, a = {a_val}: radius of curvature at θ = {th0:.2f}')
plt.show()