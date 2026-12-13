# Curvature and Radius of Curvature

This README summarizes Unit 7 of the differential calculus notes, covering the definition of curvature, the radius of curvature in Cartesian, parametric, and polar forms, and worked examples for curves such as the catenary, the folium of Descartes, the astroid, the cycloid, the cardioid, and the equiangular spiral.

## Table of Contents

1. [Notes](#notes)
   - [Overview](#overview)
   - [Mathematical Foundation](#mathematical-foundation)
   - [Derivation of the General Method](#derivation-of-the-general-method)
   - [Key Observations](#key-observations)
2. [Historical Background](#historical-background)
3. [Real-World Applications](#real-world-applications)
4. [Self-Audit](#self-audit)

## Notes

### Overview

**Curvature** measures how sharply a curve bends at a point. The notes define it as the rate at which the tangent direction changes as one moves along the curve, and the **radius of curvature** ρ as the reciprocal of that rate. This matters because:

- It converts a local geometric property (bending) into a computable quantity using derivatives.
- It gives engineers and scientists a single number describing how "tight" a curve is at each point.
- It provides the foundation for osculating circles, evolute/involute theory, and path design.
- It extends naturally to parametric and polar curves, which are common in physics and engineering.

### Mathematical Foundation

Let P be a point on the curve y = f(x) and Q a neighbouring point. Let the tangents at P and Q make angles ψ and ψ + Δψ with the positive x-axis. The arc length between P and Q is Δs.

> Curvature at P: 1/ρ = dψ/ds

> Radius of curvature: ρ = ds/dψ

**Cartesian form.** With dy/dx = tan ψ, differentiating and using dx/ds = cos ψ gives:

> ρ = (1 + y₁²)^(3/2) / y₂,  where y₁ = dy/dx and y₂ = d²y/dx²

**Note 7.1.** If the tangent at (x, y) is parallel to the y-axis, dy/dx is not defined, and one uses:

> ρ = (1 + (dx/dy)²)^(3/2) / (d²x/dy²)

**Parametric form.** For x = f(t), y = φ(t):

> ρ = (x′² + y′²)^(3/2) / (x′y″ − y′x″)

where x′ = dx/dt, y′ = dy/dt.

**Polar form.** For r = f(θ):

> ρ = (r² + r₁²)^(3/2) / (r² + 2r₁² − r r₂)

where r₁ = dr/dθ and r₂ = d²r/dθ².

### Derivation of the General Method

#### Cartesian formula

Start from dy/dx = tan ψ and differentiate with respect to x:

> d²y/dx² = sec²ψ · dψ/dx = sec²ψ · (dψ/ds) · (ds/dx)

Since dx/ds = cos ψ, rearrange:

> ds/dψ = sec²ψ · (ds/dx) / (d²y/dx²) = (1 + tan²ψ) sec ψ / (d²y/dx²)

Using sec ψ = √(1 + tan²ψ):

> ds/dψ = (1 + tan²ψ)^(3/2) / (d²y/dx²)

Replacing tan ψ by dy/dx yields the Cartesian formula.

#### Parametric formula

For x = f(t), y = φ(t), one writes dy/dx = y′/x′ and applies the Cartesian formula, using:

> d²y/dx² = (x′y″ − y′x″) / x′³

Substitution gives ρ = (x′² + y′²)^(3/2) / (x′y″ − y′x″).

#### Polar formula

The standard derivation (not shown step by step in the PDF) uses the relations between arc length, polar angle, and the angle the tangent makes with the radius vector. The PDF states the result directly and applies it in Examples 7.9–7.12.

### Key Observations

| Curve type | Formula for ρ | When to use |
|---|---|---|
| Cartesian y = f(x) | (1 + y₁²)^(3/2) / y₂ | dy/dx is finite at the point |
| Cartesian, vertical tangent | (1 + (dx/dy)²)^(3/2) / (d²x/dy²) | dy/dx is infinite at the point |
| Parametric x = f(t), y = φ(t) | (x′² + y′²)^(3/2) / (x′y″ − y′x″) | Curve given parametrically |
| Polar r = f(θ) | (r² + r₁²)^(3/2) / (r² + 2r₁² − r r₂) | Curve given in polar coordinates |

Worked examples in the PDF include:

> √x + √y = √a at (a/4, a/4): ρ = a/√2

> y = c cosh(x/c): ρ = y²/c

> x³ + y³ = 3axy at (3a/2, 3a/2): |ρ| = 3√2 a / 16

> xy² = a³ − x³ at (a, 0): |ρ| = 3a/2

> x = 3a cos θ − a cos 3θ, y = 3a sin θ − a sin 3θ: ρ = 3a sin θ

> x = a cos³θ, y = a sin³θ: ρ = 3a sin θ cos θ

> x = a(cos θ + θ sin θ), y = a(sin θ − θ cos θ): ρ = aθ

> x = a(θ + sin θ), y = a(1 − cos θ): ρ = 4a cos(θ/2)

> r = a(1 + cos θ): ρ = (2/3)√(2ar)

> rⁿ = aⁿ cos nθ: ρ = aⁿ / ((n + 1) r^(n−1))

> r = a e^(θ cot α): ρ = r cosec α

> r² = a² sec 2θ: ρ = r³/a²

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- **Isaac Newton (1642–1727), *Method of Fluxions* (written 1671, published 1736)** — introduced the idea of curvature and the osculating circle in his work on fluxions.
- **Gottfried Wilhelm Leibniz (1646–1716), *Nova Methodus pro Maximis et Minimis* (1684)** — developed the differential notation and differentiation rules used in the derivations.
- **Leonhard Euler (1707–1783), *Introductio in Analysin Infinitorum* (1748)** — systematized the analytic treatment of curves and curvature in Cartesian and polar coordinates.

**Sources:**
- Newton, I., *Method of Fluxions* (written 1671, published 1736).
- Leibniz, G. W., *Nova Methodus pro Maximis et Minimis* (1684).
- Euler, L., *Introductio in Analysin Infinitorum* (1748).
- PDF: Unit 7, "Curvature," Sections 7.1–7.2, pages 1–15 (no historical figures named).

## Real-World Applications

1. **Signal processing**
   - Curvature-like quantities describe how rapidly the phase of a signal changes.
   - Parametric and polar formulas help analyze modulated waveforms.
   - Smoothness of filters is assessed through derivative-based bending measures.
   - **Example:** A phase-modulated carrier is described by a parametric curve whose radius of curvature indicates local phase acceleration.

2. **Physics (kinematics)**
   - Radius of curvature enters the centripetal acceleration formula a = v²/ρ.
   - Particle trajectories are often given parametrically, matching the parametric formula.
   - Projectile and orbital paths are analyzed with Cartesian and polar forms.
   - **Example:** A particle on a curved track experiences centripetal acceleration inversely proportional to the local radius of curvature.

3. **Electrical engineering**
   - Transmission-line and waveguide bends are characterized by curvature.
   - Polar formulas apply to antenna radiation patterns and field lines.
   - Parametric curves model phase trajectories in control systems.
   - **Example:** A signal path on a circuit board is routed with bounded curvature to limit reflection losses.

4. **Computer graphics**
   - Curvature controls smoothness of rendered curves and surfaces.
   - Parametric formulas are used for Bézier and spline curves.
   - Radius of curvature determines tessellation density.
   - **Example:** A spline segment is subdivided more finely where its radius of curvature is small.

5. **Mechanical engineering**
   - Gear tooth profiles and cam contours are designed using curvature.
   - Radius of curvature affects contact stress in bearings.
   - Parametric formulas model linkages and mechanisms.
   - **Example:** A cam profile is shaped so its radius of curvature stays above a minimum to avoid undercutting.

6. **Economics**
   - Curvature of indifference and isoquant curves measures substitutability.
   - Derivative-based bending measures describe risk aversion.
   - Parametric curves model growth paths.
   - **Example:** The curvature of an indifference curve reflects how easily one good substitutes for another.

7. **Acoustics**
   - Curvature of wavefronts relates to focusing and diffraction.
   - Polar formulas describe radiation from curved sources.
   - Parametric curves model vibrating string shapes.
   - **Example:** A curved reflector focuses sound according to the local radius of curvature of its surface.

8. **Numerical analysis**
   - Curvature estimates guide adaptive mesh refinement.
   - Derivative-based formulas are used in finite-difference approximations.
   - Parametric forms support curve fitting.
   - **Example:** A numerical solver refines its grid where the computed curvature of the solution is large.

9. **Astronomy**
   - Orbital paths are analyzed with polar-coordinate curvature.
   - Radius of curvature describes gravitational lensing arcs.
   - Parametric curves model celestial mechanics.
   - **Example:** A comet's orbit is studied using the polar radius-of-curvature formula.

10. **Chemistry**
    - Curvature of potential-energy surfaces relates to reaction pathways.
    - Parametric curves describe molecular vibrations.
    - Derivative-based bending measures characterize transition states.
    - **Example:** A reaction coordinate is traced as a parametric curve whose curvature marks the transition state.

**Sources:**
- Signal processing: PDF Section 7.1 (parametric formula); textbook-standard (conceptual use only).
- Physics: PDF Section 7.1 (Cartesian and parametric formulas); textbook-standard (conceptual use only).
- Electrical engineering: PDF Section 7.2 (polar formula); textbook-standard (conceptual use only).
- Computer graphics: PDF Section 7.1 (parametric formula); textbook-standard (conceptual use only).
- Mechanical engineering: PDF Section 7.1 (Cartesian formula); textbook-standard (conceptual use only).
- Economics: PDF Section 7.1 (Cartesian formula); textbook-standard (conceptual use only).
- Acoustics: PDF Section 7.2 (polar formula); textbook-standard (conceptual use only).
- Numerical analysis: PDF Section 7.1 (Cartesian formula); textbook-standard (conceptual use only).
- Astronomy: PDF Section 7.2 (polar formula); textbook-standard (conceptual use only).
- Chemistry: PDF Section 7.1 (parametric formula); textbook-standard (conceptual use only).
- PDF: Unit 7, "Curvature," Sections 7.1–7.2, pages 1–15.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Notes | ρ = ds/dψ and curvature = dψ/ds | PDF p. 2 | high |
| Notes | Cartesian formula ρ = (1 + y₁²)^(3/2)/y₂ | PDF pp. 3–4 | high |
| Notes | Vertical-tangent formula ρ = (1 + (dx/dy)²)^(3/2)/(d²x/dy²) | PDF p. 4, Note 7.1 | high |
| Notes | Parametric formula ρ = (x′² + y′²)^(3/2)/(x′y″ − y′x″) | PDF p. 4 | high |
| Notes | Polar formula ρ = (r² + r₁²)^(3/2)/(r² + 2r₁² − r r₂) | PDF p. 12 | high |
| Notes | Worked-example results (√x+√y=√a, catenary, folium, etc.) | PDF pp. 4–15, Examples 7.1–7.12 | high |
| History | Newton introduced curvature and osculating circle | Textbook-standard (Newton, *Method of Fluxions*) | high |
| History | Leibniz developed differential notation | Textbook-standard (Leibniz, *Nova Methodus*, 1684) | high |
| History | Euler systematized analytic treatment of curves | Textbook-standard (Euler, *Introductio*, 1748) | high |
| Applications | a = v²/ρ centripetal acceleration | Textbook-standard (conceptual use only) | high |
| Applications | Curvature guides mesh refinement | Textbook-standard (conceptual use only) | high |
| Applications | All Example lines are described scenarios with no numbers | PDF Sections 7.1–7.2 (conceptual use only) | high |