"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install sympy numpy matplotlib

Run:
    python envelope_plot.py
"""

from sympy import symbols, cos, sin, pi, simplify, diff, Rational
from sympy.plotting import plot_parametric

t, s = symbols('t s', real=True)
p = 2   # constant

# Envelope: circle x = p cos(s), y = p sin(s)
fig = plot_parametric(
    p*cos(s), p*sin(s), (s, 0, 2*pi),
    line_color='red', show=False,
    xlim=(-5, 5), ylim=(-5, 5),
    aspect_ratio=(1, 1),
    title='Envelope of x cos(a) + y sin(a) = p',
    xlabel='x', ylabel='y',
)

# Family members: each line passes through (p cos a, p sin a)
# with direction (-sin a, cos a), so it satisfies x cos a + y sin a = p
n = 24
for k in range(n):
    a = 2*pi*k/n
    line = plot_parametric(
        p*cos(a) - t*sin(a),
        p*sin(a) + t*cos(a),
        (t, -8, 8),
        line_color='royalblue', show=False,
    )
    fig.extend(line)

fig.show()