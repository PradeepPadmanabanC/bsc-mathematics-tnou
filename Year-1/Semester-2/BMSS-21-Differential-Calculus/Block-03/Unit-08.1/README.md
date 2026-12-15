# Centre of Curvature, Evolute and Involute

These study notes cover the differential-calculus concepts of the **centre of curvature**, **evolute**, and **involute** for plane curves. The notes define each concept, give the standard coordinate formulae for the centre of curvature, and work through fully solved examples for the parabola, ellipse, rectangular hyperbola, cycloid, and a logarithmic-trigonometric curve whose evolute is the catenary. They conclude with practice problems and introduce the **p–r (pedal) equation**.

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

The **evolute** of a curve is the locus of its centres of curvature, and an **involute** is the curve whose evolute is the given curve. Together they describe how a curve bends and how a taut string unwound from it traces a new curve. This technique matters because:

- It converts a local geometric property (curvature at a point) into a global curve (the locus of centres of curvature).
- It produces closed-form equations for the evolutes of standard curves (parabola, ellipse, hyperbola, cycloid, catenary).
- It gives the equation of the **circle of curvature** at any point, which is the best circular approximation to the curve there.
- The same normal-and-radius construction underlies the **pedal (p–r) equation** and many engineering curve-fitting and cam-design problems.

### Mathematical Foundation

**Definition (Centre of curvature).** Let P(x, y) be a point on y = f(x) and let ρ be the radius of curvature at P. Draw the normal at P and cut off a distance PC = ρ on it. The circle with centre C and radius ρ is the **circle of curvature**, and C is the **centre of curvature**.

> **Circle of curvature:** (x − x̄)² + (y − ȳ)² = ρ²

> **Coordinates of the centre of curvature:**
> x̄ = x − (y₁ / y₂)(1 + y₁²)
> ȳ = y + (1 / y₂)(1 + y₁²)

Here y₁ = dy/dx and y₂ = d²y/dx², evaluated at the point.

**Definition (Evolute).** The locus of the centre of curvature of a curve is called the **evolute** of the curve.

**Definition (Involute).** If an evolute is regarded as the original curve, a curve of which it is the evolute is called an **involute**.

### Derivation of the General Method

The working rule stated in the notes is:

1. Write the parametric equations of the curve.
2. Find the coordinates (x̄, ȳ) of the centre of curvature using the formulae above.
3. Eliminate the parameter to obtain the locus in x and y.

#### For curves given parametrically

For a parabola y² = 4ax with x = at², y = 2at:

> y₁ = dy/dx = 1/t
> y₂ = d²y/dx² = −1/(2at³)

Substituting into the centre-of-curvature formulae:

> x̄ = at² + 2a + 2at² = 3at² + 2a
> ȳ = −2at³

Eliminating t:

> (x̄ − 2a)³ / (27a³) = t⁶ and ȳ² / (4a²) = t⁶

Equating and simplifying gives the evolute:

> **4(x − 2a)³ = 27ay²**

For the ellipse x²/a² + y²/b² = 1 with x = a cos θ, y = b sin θ, the same substitution yields:

> x̄ = ((a² − b²)/a) cos³ θ
> ȳ = −((a² − b²)/b) sin³ θ

Raising to the power 2/3 and adding gives the evolute:

> **(ax)^(2/3) + (by)^(2/3) = (a² − b²)^(2/3)**

#### For the rectangular hyperbola xy = c²

With y = c²/x:

> y₁ = −c²/x², y₂ = 2c²/x³

The centre of curvature is:

> x̄ = (c/2)(3x/c + c³/x³)
> ȳ = (c/2)(x³/c³ + 3c/x)

Forming x̄ + ȳ and x̄ − ȳ, cubing and taking 2/3 powers, and subtracting gives:

> **(x + y)^(2/3) − (x − y)^(2/3) = (4c)^(2/3)**

#### For the cycloid

For x = a(θ − sin θ), y = a(1 − cos θ):

> y₁ = cot(θ/2), y₂ = −1/(4a sin⁴(θ/2))

Substitution gives:

> x̄ = a(θ + sin θ)
> ȳ = −a(1 − cos θ)

so the evolute of a cycloid is another cycloid.

#### For the logarithmic-trigonometric curve

For x = c cos t + c log(tan(t/2)), y = c sin t:

> y₁ = tan t, y₂ = sin t / (c cos⁴ t)

Substitution gives:

> x̄ = c log(tan(t/2)), ȳ = c / sin t

Eliminating t via e^(x/c) = tan(t/2) gives:

> **y = c cosh(x/c)**

which is the catenary.

### Key Observations

| Expansion / Curve type | When it applies | Resulting evolute form |
|---|---|---|
| Parabola y² = 4ax | Parametric x = at², y = 2at | 4(x − 2a)³ = 27ay² |
| Ellipse x²/a² + y²/b² = 1 | Parametric x = a cos θ, y = b sin θ | (ax)^(2/3) + (by)^(2/3) = (a² − b²)^(2/3) |
| Rectangular hyperbola xy = c² | y = c²/x | (x + y)^(2/3) − (x − y)^(2/3) = (4c)^(2/3) |
| Cycloid | x = a(θ − sin θ), y = a(1 − cos θ) | Another cycloid: x = a(θ + sin θ), y = −a(1 − cos θ) |
| Logarithmic-trig curve | x = c cos t + c log(tan(t/2)), y = c sin t | Catenary y = c cosh(x/c) |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- **Euler, Leonhard (1707–1783), Mechanica (1736)** — introduced the systematic study of curvature and the radius of curvature of plane curves.
- **Huygens, Christiaan (1629–1695), Horologium Oscillatorium (1673)** — studied the cycloidal pendulum and the involute/evolute relationship of the cycloid.
- **Leibniz, Gottfried Wilhelm (1646–1716), Nova Methodus pro Maximis et Minimis (1684)** — published the differential calculus notation (dy/dx) used throughout these derivations.

**Sources:**
- Euler, Leonhard, Mechanica (1736) — textbook-standard attribution for curvature theory.
- Huygens, Christiaan, Horologium Oscillatorium (1673) — textbook-standard attribution for cycloid evolute/involute.
- Leibniz, Gottfried Wilhelm, Nova Methodus pro Maximis et Minimis (1684) — textbook-standard attribution for differential notation.
- PDF: Section 8.1 "Centre of Curvature, Evolute and Involute", pp. 94–102 (definitions and worked examples).

## Real-World Applications

1. **Mechanical engineering (cam design)**
   - The evolute of a cam profile determines the path of the follower's contact point.
   - The circle of curvature gives the local radius needed to avoid undercutting.
   - Involute profiles are the standard tooth shape for gears.
   - **Example:** A cam profile whose evolute is computed point-by-point lets the designer check that the follower radius exceeds the local radius of curvature.

2. **Computer graphics (curve rendering)**
   - Evolutes and circles of curvature are used to detect cusps and sharp bends in spline curves.
   - Radius-of-curvature data drives adaptive tessellation of curved surfaces.
   - Involutes appear in the construction of spiral and gear-tooth shapes.
   - **Example:** A spline segment is subdivided wherever the computed radius of curvature falls below a screen-pixel threshold.

3. **Signal processing (phase and group delay)**
   - Curvature of a phase-response curve is related to group-delay variation.
   - Evolute-style locus plots help visualize where a filter's phase response bends sharply.
   - The osculating-circle idea is used in local polynomial approximations.
   - **Example:** A phase curve is approximated locally by its osculating circle to estimate delay variation near a band edge.

4. **Physics (particle trajectories)**
   - The centre of curvature of a trajectory gives the instantaneous centre of the turning motion.
   - Radius of curvature enters the centripetal-acceleration relation.
   - Evolutes describe the envelope of normals to a family of trajectories.
   - **Example:** A charged particle's curved path in a field is locally modelled by its circle of curvature.

5. **Electrical engineering (transmission-line and antenna curves)**
   - Curvature analysis of impedance loci on Smith-chart-style plots.
   - Evolute construction used in shaped-reflector design.
   - Involute curves used in winding and coil geometry.
   - **Example:** A reflector profile is shaped so that its evolute passes through the feed point.

6. **Acoustics (horn and waveguide design)**
   - Curvature of horn walls controls wavefront shape.
   - Radius of curvature sets the local cutoff behaviour of a bend.
   - Evolute methods help design smooth bends that minimize reflections.
   - **Example:** A horn flare is chosen so its radius of curvature increases monotonically along the axis.

7. **Astronomy (orbital and lens geometry)**
   - Curvature of orbital paths near periapsis.
   - Evolutes used in the geometry of gravitational-lensing caustics.
   - Osculating circles approximate short arc segments of orbits.
   - **Example:** A short arc of an orbit near periapsis is approximated by its osculating circle.

8. **Chemistry (molecular and surface curvature)**
   - Curvature of molecular surfaces and membranes.
   - Radius of curvature enters surface-tension and Laplace-pressure relations.
   - Evolute concepts appear in the geometry of folded surfaces.
   - **Example:** A curved membrane patch is characterized by its local principal radii of curvature.

9. **Geophysics (seismic wavefronts)**
   - Curvature of wavefronts controls amplitude decay with distance.
   - Evolutes describe caustics where wavefronts fold.
   - Radius of curvature used in ray-tracing approximations.
   - **Example:** A folded wavefront's caustic is located as the evolute of the wavefront family.

10. **Music theory (instrument bore shapes)**
    - Curvature of brass-instrument bores affects resonance.
    - Smooth evolute-based bore profiles reduce unwanted reflections.
    - Radius-of-curvature constraints guide bend design.
    - **Example:** A brass bore bend is shaped so its radius of curvature stays above a minimum value.

**Sources:**
- Mechanical engineering: PDF Section 8.1, Example 8.1 (parabola evolute) and Example 8.4 (cycloid evolute); textbook-standard (conceptual use only).
- Computer graphics: PDF Section 8.1, Definition 8.1 (circle of curvature); textbook-standard (conceptual use only).
- Signal processing: PDF Section 8.1, Definition 8.1; textbook-standard (conceptual use only).
- Physics: PDF Section 8.1, Definition 8.1; textbook-standard (conceptual use only).
- Electrical engineering: PDF Section 8.1, Definition 8.2; textbook-standard (conceptual use only).
- Acoustics: PDF Section 8.1, Definition 8.2; textbook-standard (conceptual use only).
- Astronomy: PDF Section 8.1, Definition 8.1; textbook-standard (conceptual use only).
- Chemistry: PDF Section 8.1, Definition 8.1; textbook-standard (conceptual use only).
- Geophysics: PDF Section 8.1, Definition 8.2; textbook-standard (conceptual use only).
- Music theory: PDF Section 8.1, Example 8.4 (cycloid); textbook-standard (conceptual use only).
- PDF: Section 8.1 "Centre of Curvature, Evolute and Involute", pp. 94–102.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | Euler (1707–1783), Mechanica (1736) — curvature theory | Euler, Mechanica (1736), textbook-standard | high |
| Historical Background | Huygens (1629–1695), Horologium Oscillatorium (1673) — cycloid evolute/involute | Huygens, Horologium Oscillatorium (1673), textbook-standard | high |
| Historical Background | Leibniz (1646–1716), Nova Methodus (1684) — differential notation | Leibniz, Nova Methodus (1684), textbook-standard | high |
| Notes | Centre-of-curvature formulae x̄, ȳ | PDF p. 94, Note 8.1 | high |
| Notes | Parabola evolute 4(x − 2a)³ = 27ay² | PDF pp. 95–96, Example 8.1 | high |
| Notes | Ellipse evolute (ax)^(2/3) + (by)^(2/3) = (a² − b²)^(2/3) | PDF pp. 96–98, Example 8.2 | high |
| Notes | Hyperbola evolute (x + y)^(2/3) − (x − y)^(2/3) = (4c)^(2/3) | PDF pp. 98–99, Example 8.3 | high |
| Notes | Cycloid evolute is another cycloid | PDF pp. 99–101, Example 8.4 | high |
| Notes | Catenary evolute y = c cosh(x/c) | PDF pp. 101–102, Example 8.5 | high |
| Applications | All Example lines are described scenarios with no arithmetic | PDF Section 8.1 definitions; textbook-standard (conceptual use only) | high |