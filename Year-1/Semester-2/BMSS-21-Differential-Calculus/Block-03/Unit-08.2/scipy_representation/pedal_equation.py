"""
Setup:
    python3 -m venv /tmp/venv
    source /tmp/venv/bin/activate
    pip install numpy scipy matplotlib

Run:
    python pedal_equation.py
"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from scipy.optimize import approx_fprime

a = 2.0

def point(theta):
    """(x, y) on the lemniscate, taking r >= 0."""
    r = a*np.sqrt(max(np.cos(2*theta), 0.0))
    return np.array([r*np.cos(theta), r*np.sin(theta)])

def tangent(theta):
    """Unit tangent, differentiated numerically with SciPy."""
    dx = approx_fprime([theta], lambda t: point(t[0])[0], 1e-8)[0]
    dy = approx_fprime([theta], lambda t: point(t[0])[1], 1e-8)[0]
    T = np.array([dx, dy])
    return T/np.linalg.norm(T)

# ---- Figure and fixed curves ----
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
plt.subplots_adjust(bottom=0.28)

t = np.linspace(-np.pi/4, np.pi/4, 1000)
xy = np.array([point(ti) for ti in t])
ax1.plot(xy[:, 0], xy[:, 1], 'b')
ax1.plot(-xy[:, 0], -xy[:, 1], 'b')

tan_line, = ax1.plot([], [], 'g', label='tangent')
r_line, = ax1.plot([], [], 'k--', label='r')
p_line, = ax1.plot([], [], 'r', label='p')
pt, = ax1.plot([], [], 'ko')
foot, = ax1.plot([], [], 'ro')
ax1.set_xlim(-2.5, 2.5)
ax1.set_ylim(-2.0, 2.0)
ax1.set_aspect('equal')
ax1.grid(True)
ax1.legend(loc='upper left')
ax1.set_title(r'$r^2=a^2\cos 2\theta$')

rv = np.linspace(0, a, 500)
ax2.plot(rv, rv**3/a**2, 'r', label=r'$p=r^3/a^2$')
marker, = ax2.plot([], [], 'ko', label='current (r, p)')
ax2.set_xlabel('r')
ax2.set_ylabel('p')
ax2.set_title('Pedal equation')
ax2.grid(True)
ax2.legend()

info = fig.text(0.5, 0.15, '', ha='center', fontsize=12, family='monospace')

# ---- Slider (degrees) ----
ax_s = plt.axes([0.15, 0.06, 0.7, 0.04])
slider = Slider(ax_s, r'$\theta$ (deg)', -45, 225, valinit=18, valstep=0.5)

def update(deg):
    theta = np.deg2rad(deg)
    c = np.cos(2*theta)
    items = [tan_line, r_line, p_line, pt, foot, marker]

    if c < -1e-9:                      # r^2 < 0: no real point
        for item in items:
            item.set_visible(False)
        info.set_text(f'theta = {deg:6.1f} deg : no real r (cos 2θ < 0)')
        fig.canvas.draw_idle()
        return

    for item in items:
        item.set_visible(True)

    P = point(theta)
    r = np.linalg.norm(P)

    if c < 1e-9:                       # at the pole: tangent at ±45 deg
        r, p = 0.0, 0.0
        P = F = np.zeros(2)
        u = np.array([np.cos(theta), np.sin(theta)])
        ends = np.array([-u, u])
    else:
        T = tangent(theta)
        F = P - np.dot(P, T)*T         # foot of perpendicular from pole
        p = np.linalg.norm(F)
        d = P - F
        if np.linalg.norm(d) < 0.3:    # keep the tangent visible
            d = T
        ends = np.array([F - 0.3*d, P + 0.3*d])

    tan_line.set_data(ends[:, 0], ends[:, 1])
    r_line.set_data([0, P[0]], [0, P[1]])
    p_line.set_data([0, F[0]], [0, F[1]])
    pt.set_data([P[0]], [P[1]])
    foot.set_data([F[0]], [F[1]])
    marker.set_data([r], [p])
    info.set_text(f'theta = {deg:6.1f} deg    r = {r:.4f}    '
                  f'p = {p:.4f}    r^3/a^2 = {r**3/a**2:.4f}')
    fig.canvas.draw_idle()

slider.on_changed(update)
update(slider.val)
plt.show()