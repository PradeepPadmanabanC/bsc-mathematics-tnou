"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python envelope_quadric.py
"""

import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# ---------- Symbolic derivation of the envelope ----------
x, y, m = sp.symbols('x y m', real=True)
a = sp.symbols('a', positive=True)

F = y - m*x - a/m                 # F(x, y, m) = 0  (the family)
dFdm = sp.diff(F, m)              # dF/dm = 0

# Solve dF/dm = 0 for m, substitute back into F = 0 and eliminate m
m_sols = sp.solve(dFdm, m)        # m = ± sqrt(a/x)
print("m from dF/dm = 0:", m_sols)

env = sp.simplify(F.subs(m, m_sols[0]))   # y - 2*sqrt(a*x)  (for m > 0)
y_env = sp.solve(env, y)[0]
print("Envelope branch (m>0): y =", y_env)

# Check that y^2 = 4ax follows: eliminate m via resultant
res = sp.factor(sp.resultant(sp.numer(sp.together(F)), sp.numer(sp.together(dFdm)), m))
print("Eliminant of m:", res)      # proportional to (y**2 - 4*a*x)

# ---------- Numeric plotting ----------
a_val = 1.0
y_line = sp.lambdify((x, m), (m*x + a/m).subs(a, a_val), 'numpy')
y_up   = sp.lambdify(x, y_env.subs(a, a_val), 'numpy')

xs = np.linspace(0, 8, 600)
fig, ax = plt.subplots(figsize=(8, 8))

# Members of the family (straight lines)
for mv in [0.25, 0.5, 1, 2, 4, -0.25, -0.5, -1, -2, -4]:
    ax.plot(xs, y_line(xs, mv), color='steelblue', lw=0.9, alpha=0.7)
    # Point where each line touches the envelope: x = a/m^2, y = 2a/m
    xt, yt = a_val/mv**2, 2*a_val/mv
    if xt <= 8:
        ax.plot(xt, yt, 'ko', ms=4)

# Envelope: y^2 = 4ax  ->  y = ± 2 sqrt(a x)
ax.plot(xs,  y_up(xs), 'r', lw=2.5, label=r'Envelope: $y^2 = 4ax$')
ax.plot(xs, -y_up(xs), 'r', lw=2.5)

ax.set_xlim(-0.5, 8)
ax.set_ylim(-8, 8)
ax.set_aspect('equal')
ax.axhline(0, color='gray', lw=0.5); ax.axvline(0, color='gray', lw=0.5)
ax.set_title(r'Lines $y = mx + a/m$ and their envelope (a = %g)' % a_val)
ax.set_xlabel('x'); ax.set_ylabel('y')
ax.legend()
plt.show()