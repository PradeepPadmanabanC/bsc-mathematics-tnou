"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python envelope_two_parameter.py
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# ---------- 1. Symbolic derivation ----------
x, y, t = sp.symbols('x y t', real=True)
c = sp.symbols('c', positive=True)

a = c*sp.cos(t)
b = c*sp.sin(t)                       # guarantees a**2 + b**2 = c**2

F  = x/a + y/b - 1                    # family of lines
dF = sp.diff(F, t)                    # dF/dt = 0  (envelope condition)

sol = sp.solve([F, dF], [x, y], dict=True)[0]
x_env = sp.simplify(sol[x])
y_env = sp.simplify(sol[y])
print("Envelope (parametric):")
print("  x =", x_env)                  # c*cos(t)**3
print("  y =", y_env)                  # c*sin(t)**3

# ---------- 2. Check that it satisfies x^(2/3) + y^(2/3) = c^(2/3) ----------
check = sp.lambdify((t, c),
        sp.Abs(x_env)**sp.Rational(2, 3) + sp.Abs(y_env)**sp.Rational(2, 3)
        - c**sp.Rational(2, 3), 'numpy')
tt = np.linspace(0.01, np.pi/2 - 0.01, 200)
print("max |x^(2/3)+y^(2/3)-c^(2/3)| =", np.max(np.abs(check(tt, 2.0))))

# ---------- 3. Plot ----------
c_val = 5.0
fx = sp.lambdify(t, x_env.subs(c, c_val), 'numpy')
fy = sp.lambdify(t, y_env.subs(c, c_val), 'numpy')

fig, ax = plt.subplots(figsize=(7, 7))

# some members of the family: line joining (a,0) and (0,b)
for ti in np.linspace(0.05, np.pi/2 - 0.05, 25):
    a_i, b_i = c_val*np.cos(ti), c_val*np.sin(ti)
    ax.plot([a_i, 0], [0, b_i], color='steelblue', lw=0.8, alpha=0.6)

# envelope (full astroid: use all four quadrants by symmetry)
T = np.linspace(0, 2*np.pi, 600)
ax.plot(c_val*np.cos(T)**3, c_val*np.sin(T)**3,
        color='crimson', lw=2.5, label=r'$x^{2/3}+y^{2/3}=c^{2/3}$')

# highlight tangency points of a few lines with the envelope
for ti in [0.3, 0.7, 1.1]:
    ax.plot(fx(ti), fy(ti), 'ko', ms=5)

ax.set_aspect('equal')
ax.set_xlim(-0.5, c_val + 0.5); ax.set_ylim(-0.5, c_val + 0.5)
ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5)
ax.set_title(r'Envelope of $x/a + y/b = 1$ with $a^2+b^2=c^2$ (c=5)')
ax.legend()
plt.show()