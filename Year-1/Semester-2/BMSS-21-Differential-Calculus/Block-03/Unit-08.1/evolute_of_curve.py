"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python evolute_of_curve.py
"""

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# --- Symbolic part ---------------------------------------------------------
t = sp.symbols('t', real=True, nonzero=True)
c = sp.symbols('c', positive=True)

# Parametrisation of xy = c^2
x = c * t
y = c / t

xp, yp = sp.diff(x, t), sp.diff(y, t)
xpp, ypp = sp.diff(xp, t), sp.diff(yp, t)

# Centre of curvature
factor = (xp**2 + yp**2) / (xp * ypp - yp * xpp)
X = sp.simplify(x - yp * factor)
Y = sp.simplify(y + xp * factor)

print("Evolute X(t) =", X)   # c*(3*t**4 + 1)/(2*t**3)
print("Evolute Y(t) =", Y)   # c*(t**4 + 3)/(2*t)

# --- Numeric part ----------------------------------------------------------
c_val = 1.0
fx = sp.lambdify(t, x.subs(c, c_val), 'numpy')
fy = sp.lambdify(t, y.subs(c, c_val), 'numpy')
fX = sp.lambdify(t, X.subs(c, c_val), 'numpy')
fY = sp.lambdify(t, Y.subs(c, c_val), 'numpy')

# Positive and negative branches are plotted separately so that
# no line is drawn across the t = 0 singularity.
t_pos = np.linspace(0.3, 4, 800)
t_neg = -t_pos

fig, ax = plt.subplots(figsize=(7, 7))

for tt, show_label in ((t_pos, True), (t_neg, False)):
    ax.plot(fx(tt), fy(tt), 'b', lw=2,
            label='Hyperbola $xy=c^2$' if show_label else None)
    ax.plot(fX(tt), fY(tt), 'r--', lw=2,
            label='Evolute' if show_label else None)

# Mark the vertex (c, c) and its centre of curvature (2c, 2c)
ax.plot([c_val, 2*c_val], [c_val, 2*c_val], 'ko')
ax.annotate('vertex', (c_val, c_val), textcoords='offset points', xytext=(8, -12))
ax.annotate('centre of curvature', (2*c_val, 2*c_val),
            textcoords='offset points', xytext=(8, 4))

ax.axhline(0, color='gray', lw=0.5)
ax.axvline(0, color='gray', lw=0.5)
ax.set_xlim(-6, 6)
ax.set_ylim(-6, 6)
ax.set_aspect('equal')
ax.grid(alpha=0.3)
ax.legend()
ax.set_title(r'Rectangular hyperbola and its evolute  ($c=1$)')
plt.show()