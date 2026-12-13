"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python radius_of_curvature.py
"""


import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

# ---------- symbolic part ----------
t = sp.symbols('t', real=True)
a = sp.symbols('a', positive=True)

x = a*sp.cos(t)**4
y = a*sp.sin(t)**4

xp, yp   = sp.diff(x, t), sp.diff(y, t)
xpp, ypp = sp.diff(xp, t), sp.diff(yp, t)

num = xp*ypp - yp*xpp            # x'y'' - y'x''
den = xp**2 + yp**2              # x'^2 + y'^2

R  = sp.Abs(den**sp.Rational(3, 2) / num)   # radius of curvature
cx = x - yp*den/num                          # centre of curvature
cy = y + xp*den/num

t0 = sp.pi/4
R0  = sp.simplify(R.subs(t, t0))
cx0 = sp.simplify(cx.subs(t, t0))
cy0 = sp.simplify(cy.subs(t, t0))
P0  = (sp.simplify(x.subs(t, t0)), sp.simplify(y.subs(t, t0)))

print("Point            :", P0)
print("Radius at t=pi/4 :", R0)       # a*sqrt(2)/2 = a/sqrt(2)
print("Centre           :", (cx0, cy0))   # (3a/4, 3a/4)

# ---------- numeric plot (choose a value of a) ----------
a_val = 1.0
sub = {a: a_val}

fx = sp.lambdify(t, x.subs(sub), 'numpy')
fy = sp.lambdify(t, y.subs(sub), 'numpy')

tt = np.linspace(0, np.pi/2, 400)
px, py = float(P0[0].subs(sub)), float(P0[1].subs(sub))
c_x, c_y = float(cx0.subs(sub)), float(cy0.subs(sub))
r = float(R0.subs(sub))

th = np.linspace(0, 2*np.pi, 400)

fig, ax = plt.subplots(figsize=(7, 7))
ax.plot(fx(tt), fy(tt), 'b', lw=2, label=r'$\sqrt{x}+\sqrt{y}=\sqrt{a}$')
ax.plot(c_x + r*np.cos(th), c_y + r*np.sin(th), 'g--', label='circle of curvature')
ax.plot([px, c_x], [py, c_y], 'r', lw=2, label=f'radius = a/√2 ≈ {r:.4f}')
ax.plot(px, py, 'ko')
ax.plot(c_x, c_y, 'rs')
ax.annotate('(a/4, a/4)', (px, py), textcoords='offset points', xytext=(-60, -15))
ax.annotate('centre', (c_x, c_y), textcoords='offset points', xytext=(8, 8))

ax.set_aspect('equal')
ax.axhline(0, color='k', lw=0.5); ax.axvline(0, color='k', lw=0.5)
ax.set_xlim(-0.3, 1.6); ax.set_ylim(-0.3, 1.6)
ax.legend(); ax.grid(alpha=0.3)
ax.set_title(f'Radius of curvature at (a/4, a/4), a = {a_val}')
plt.show()