"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python envelope_plot_circle.py
"""

from sympy import symbols, diff, solve, simplify, cos, sin, pi, Eq
from sympy.plotting import plot_parametric

x, y, alpha, s, u = symbols('x y alpha s u', real=True)
a = symbols('a', positive=True)

# 1) Derive the envelope
F  = (x - alpha)**2 + y**2 - a**2
dF = diff(F, alpha)                      # -2*(x - alpha)

x_sol = solve(dF, x)[0]                  # x = alpha
y_sol = solve(F.subs(x, x_sol), y)       # [-a, a]
print("dF/dalpha = 0  ->  x =", x_sol)
print("Envelope: y =", y_sol)            # [-a, a]

# 2) Plot envelope and members of the family (take a = 2)
a_val = 2

# Envelope lines y = +a and y = -a, drawn parametrically
fig = plot_parametric(
    u, a_val, (u, -8, 8),
    line_color='red', show=False,
    xlim=(-8, 8), ylim=(-4, 4),
    aspect_ratio=(1, 1),
    title='Envelope of (x - alpha)^2 + y^2 = a^2',
    xlabel='x', ylabel='y',
)
fig.extend(plot_parametric(u, -a_val, (u, -8, 8), line_color='red', show=False))

# Members of the family: circles centred at (alpha, 0), radius a
for al in range(-6, 7, 1):
    circle = plot_parametric(
        al + a_val*cos(s), a_val*sin(s), (s, 0, 2*pi),
        line_color='royalblue', show=False,
    )
    fig.extend(circle)

fig.show()