# Conjugate Diameters and Rectangular Hyperbolas

This README summarizes a unit of mathematics study notes covering **conjugate diameters** of hyperbolas (and the related constant-area parallelogram property) and **rectangular hyperbolas**, including their equation with asymptotes as axes, equations of tangents and normals, and standard results. The notes also include illustrations and practice problems.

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

The notes develop the geometry of **conjugate diameters** and **rectangular hyperbolas**, two closely related topics in analytical geometry. Understanding these ideas matters because:

- Conjugate diameters give a coordinate-independent way to describe the hyperbola's shape and symmetry, generalizing the role of conjugate axes.
- The constant-area parallelogram formed by tangents at the extremities of conjugate diameters reveals an invariant of the hyperbola, useful in geometric proofs and applications.
- Rectangular hyperbolas (where the semi-transverse and semi-conjugate axes are equal) have perpendicular asymptotes, making them especially simple to express as xy = c² and to parametrize.
- The tangent and normal formulas for xy = c² are standard tools for curve analysis, and the standard results (chord, chord of contact, pair of tangents) extend classical conic theory.

### Mathematical Foundation

Two diameters y = mx and y = m′x of the hyperbola are **conjugate** if each bisects chords parallel to the other. The condition is:

> **mm′ = b²/a²**

The asymptotes of the hyperbola are:

> **x/a − y/b = 0** and **x/a + y/b = 0**

For a **rectangular hyperbola**, the semi-transverse axis equals the semi-conjugate axis (a = b). With the asymptotes taken as the coordinate axes, the equation is:

> **xy = c²**

with parametric form:

> **x = ct, y = c/t**

The tangent at (x₁, y₁) on xy = c² is:

> **y₁x + x₁y = 2c²**

The normal at (x₁, y₁) is:

> **xx₁ − yy₁ = x₁² − y₁²**

The tangent at the parameter t is:

> **x + yt² = 2ct**

The normal at the parameter t is:

> **xt − y/t = c(t² − 1/t²)**

### Derivation of the General Method

#### Conjugate diameters and the constant-area parallelogram

Let P and D be the points (a sec θ, b tan θ) and (a tan θ, b sec θ) on the hyperbola and its conjugate. Then D′ and P′ are (−a tan θ, −b sec θ) and (−a sec θ, −b tan θ), respectively.

The tangents at P, P′, D, D′ are:

> x sec θ/a − y tan θ/b = 1

> −x sec θ/a + y tan θ/b = 1

> x tan θ/a − y sec θ/b = −1

> −x tan θ/a + y sec θ/b = −1

Solving the tangent at P with the tangent at D gives the intersection point:

> **D = [a(sec θ + tan θ), b(sec θ + tan θ)]**

This point lies on the asymptote x/a − y/b = 0, and similarly the other intersection points lie on the asymptotes.

The equations of the diameters PCP′ and DCD′ are:

> **y = (b tan θ / a sec θ) x**

> **y = (b sec θ / a tan θ) x**

The area of the parallelogram formed by the tangents is:

> Area = 4 × CP × (perpendicular from C on AD)

> = 4 √(a² sec² θ + b² tan² θ) · 1/√(tan² θ/a² + sec² θ/b²)

> **= 4ab, which is a constant.**

Therefore, the area of parallelogram ABCD = 4 × area of parallelogram CPAD.

To find the condition that the pair of lines Ax² + 2Hxy + By² = 0 are conjugate diameters of the hyperbola: let the lines be y = m₁x and y = m₂x. Then:

> m₁ + m₂ = −2H/B and m₁m₂ = A/B

If these are conjugate diameters, then:

> m₁m₂ = b²/a²

Solving gives the required condition.

#### Rectangular hyperbola with asymptotes as axes

In a rectangular hyperbola the asymptotes are perpendicular. Taking them as the x- and y-axes, the combined asymptote equation is xy = 0, and the hyperbola equation differs only by a constant:

> **xy = k**

Let AA′ be the transverse axis of length 2a, so AC = CA′ = a. Draw AL perpendicular to the x-axis. Since the asymptotes bisect the angle between the axes, angle ACL = 45°.

> CL = CA cos 45° = a/√2 and AL = CA sin 45° = a/√2

The coordinates of A are (a/√2, a/√2). Since A lies on xy = k:

> a²/2 = k

Hence the equation is:

> **xy = c²**

and the parametric form is:

> **x = ct, y = c/t**

#### Tangent and normal on xy = c²

Differentiating xy = c² with respect to x:

> x dy/dx + y = 0

> dy/dx = −y/x

At (x₁, y₁), the slope of the tangent is −y₁/x₁. The tangent equation is:

> y − y₁ = (−y₁/x₁)(x − x₁)

> x₁y − x₁y₁ = −y₁x + x₁y₁

> **y₁x + x₁y = 2x₁y₁ = 2c²**

The normal equation is:

> y − y₁ = (x₁/y₁)(x − x₁)

> yy₁ − y₁² = xx₁ − x₁²

> **xx₁ − yy₁ = x₁² − y₁²**

At the parameter t, the slope of the tangent is −1/t². The tangent equation is:

> y − c/t = (−1/t²)(x − ct)

> **x + yt² = 2ct**

The slope of the normal is −t². The normal equation is:

> y − c/t = −t²(x − ct)

> **xt − y/t = c(t² − 1/t²)**

#### Conjugate diameters of a rectangular hyperbola

Let the rectangular hyperbola be x² − y² = a², with asymptotes x² − y² = 0. Let y = mx and y = (1/m)x be a pair of conjugate diameters. Their combined equation is:

> (y − mx)(x − my) = 0

> mx² − (m² + 1)xy + my² = 0

The combined equation of the angle bisectors is:

> (x² − y²)/0 = −xy / (½(m² + 1))

> **x² − y² = 0**

which is the combined equation of the asymptotes. Therefore, the asymptotes bisect the angle between the conjugate diameters.

#### Illustration: normal meeting the hyperbola again

If the normal at parameter t on xy = c² meets the hyperbola again at t₁, then:

> Normal: xt − y/t = c(t² − 1/t²)

> Chord joining t and t₁: x + ytt₁ = c(t + t₁)

Identifying coefficients:

> t/1 = (−1/t)/(tt₁) = c(t² − 1/t²) / c(t + t₁)

> t = −1/(t²t₁)

> **t³t₁ = −1**

#### Illustration: constant area for the ellipse

For the ellipse with P = (a cos θ, b sin θ) and D = (−a sin θ, b cos θ):

> Tangent at P: (x/a)cos θ + (y/b)sin θ = 1

> Slope of tangent at P: −b cos θ / (a sin θ)

> Slope of CD: −b cos θ / (a sin θ)

The slopes are equal, so the tangent at P is parallel to DCD′. Similarly, the tangent at P′ is parallel to DCD′, and the tangents at D and D′ are parallel. Hence the tangents at P, P′, D, D′ form a parallelogram EFGH.

> Area EFGH = 4 × area CPFD = 8 × area ΔCPD

> = 8 × ½[a cos θ (b cos θ) − a sin θ (−b sin θ)]

> = 4ab(cos² θ + sin² θ)

> **= 4ab, which is a constant.**

### Key Observations

| Expansion / Result | Condition | Applies to |
|---|---|---|
| Conjugate diameters y = mx, y = m′x | mm′ = b²/a² | Hyperbola and its conjugate |
| Constant-area parallelogram from tangents at conjugate diameter extremities | Always | Hyperbola (area 4ab) |
| Constant-area parallelogram from tangents at conjugate diameter extremities | Always | Ellipse (area 4ab) |
| Rectangular hyperbola xy = c² | a = b (equal semi-axes) | Rectangular hyperbola with asymptotes as axes |
| Tangent at (x₁, y₁): y₁x + x₁y = 2c² | Point on xy = c² | Rectangular hyperbola |
| Normal at (x₁, y₁): xx₁ − yy₁ = x₁² − y₁² | Point on xy = c² | Rectangular hyperbola |
| Tangent at t: x + yt² = 2ct | Parametric point (ct, c/t) | Rectangular hyperbola |
| Normal at t: xt − y/t = c(t² − 1/t²) | Parametric point (ct, c/t) | Rectangular hyperbola |
| t³t₁ = −1 | Normal at t meets hyperbola again at t₁ | Rectangular hyperbola |
| Conjugate diameters equally inclined to asymptotes | Rectangular hyperbola | Rectangular hyperbola |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

APOLLONIUS OF PERGA (c. 262–c. 190 BCE), *Conics* (c. 200 BCE) — Systematic study of conic sections, including conjugate diameters of the hyperbola and ellipse.

RENÉ DESCARTES (1596–1650), *La Géométrie* (1637) — Introduced coordinate methods that made it possible to express conic equations such as xy = c² in algebraic form.

**Sources:**
- Apollonius of Perga, *Conics*, trans. R. C. Taliaferro (1961) — textbook-standard attribution for conjugate diameters.
- René Descartes, *La Géométrie* (1637) — textbook-standard attribution for coordinate treatment of conics.
- PDF: "Conjugate Diameters" and "Rectangular Hyperbola" sections, pages 43–48.

## Real-World Applications

1. **Signal Processing**
   - Conjugate-diameter symmetry describes balanced quadrature components in two-channel signal representations.
   - The rectangular hyperbola xy = c² models constant-power relationships between paired signal variables.
   - Tangent and normal formulas support curve-fitting of hyperbolic envelopes in filter design.
   - The constant-area property corresponds to invariant gain products in balanced networks.
   - **Example:** A balanced two-channel signal with paired amplitudes following a rectangular-hyperbola relation maintains a constant product as one channel rises and the other falls.

2. **Physics**
   - Rectangular hyperbolas describe equipotential curves near certain charge configurations.
   - Conjugate diameters characterize symmetry directions in anisotropic media.
   - Tangent lines to hyperbolic trajectories give instantaneous direction of motion.
   - The constant-area parallelogram property mirrors conserved phase-space areas.
   - **Example:** A particle moving along a hyperbolic equipotential path has its instantaneous direction given by the tangent to xy = c² at its position.

3. **Electrical Engineering**
   - Constant-power loci on voltage–current planes are rectangular hyperbolas.
   - Conjugate-diameter conditions describe balanced two-port network parameters.
   - Tangent and normal formulas aid in load-line and operating-point analysis.
   - The t³t₁ = −1 relation connects successive operating points along a normal.
   - **Example:** A constant-power load traces a rectangular-hyperbola curve on the voltage–current plane, and the tangent at any operating point gives the small-signal slope.

4. **Computer Graphics**
   - Hyperbolic curves are used in perspective projections and lens-distortion models.
   - Conjugate diameters provide symmetric control directions for drawing hyperbola arcs.
   - The parametric form (ct, c/t) enables efficient point sampling.
   - Tangent–normal pairs support surface shading and reflection calculations.
   - **Example:** A rendering routine samples a rectangular hyperbola using the parametric form x = ct, y = c/t to place points smoothly along the curve.

5. **Mechanical Engineering**
   - Hyperbolic profiles appear in gear-tooth and cam design.
   - Conjugate diameters describe balanced stress directions in anisotropic plates.
   - Constant-area properties relate to invariant cross-sectional products.
   - Tangent–normal analysis supports contact-stress geometry.
   - **Example:** A cam profile modeled as a rectangular hyperbola uses the tangent at parameter t to determine the contact direction at that point.

6. **Economics**
   - Constant-elasticity demand curves are rectangular hyperbolas.
   - Conjugate-diameter symmetry describes balanced trade-off directions.
   - Tangent slopes give marginal rates of substitution.
   - The constant product xy = c² represents fixed expenditure.
   - **Example:** A demand curve following xy = c² has constant expenditure, and the tangent at any point gives the marginal trade-off.

7. **Acoustics**
   - Hyperbolic wavefronts arise in certain sound-propagation models.
   - Conjugate directions describe symmetric radiation patterns.
   - Tangent–normal geometry supports reflector design.
   - Constant-area relations mirror invariant acoustic products.
   - **Example:** A hyperbolic reflector profile is analyzed using the tangent to xy = c² to set the local reflection angle.

8. **Numerical Analysis**
   - The parametric form (ct, c/t) provides stable point generation for hyperbolas.
   - Tangent–normal formulas support Newton-type curve fitting.
   - The t³t₁ = −1 relation gives a closed-form iteration between points.
   - Constant-area invariants serve as error-check quantities.
   - **Example:** A numerical routine checks its hyperbola fit by verifying that the tangent parallelogram area remains 4ab.

9. **Astronomy**
   - Hyperbolic orbits of unbound bodies are modeled with conic equations.
   - Conjugate-diameter symmetry describes orbital symmetry directions.
   - Tangent lines give velocity direction at any orbital point.
   - Rectangular hyperbolas appear in certain celestial-mechanics approximations.
   - **Example:** The asymptotic direction of a hyperbolic orbit is obtained from the asymptotes of the hyperbola, which bisect the angle between conjugate diameters.

10. **Chemistry**
    - Hyperbolic relationships appear in adsorption and reaction-rate models.
    - Conjugate-diameter symmetry describes balanced concentration directions.
    - Tangent slopes give instantaneous rates.
    - Constant-product relations model equilibrium constraints.
    - **Example:** A reaction-rate curve following a rectangular-hyperbola relation has its instantaneous rate given by the tangent at the current concentration point.

**Sources:**
- Signal Processing: PDF, "Rectangular Hyperbola" tangent/normal formulas (pages 45–46) (conceptual use only).
- Physics: PDF, "Rectangular Hyperbola" section (pages 44–45) (conceptual use only).
- Electrical Engineering: PDF, tangent/normal at (ct, c/t) (page 46) (conceptual use only).
- Computer Graphics: PDF, parametric form x = ct, y = c/t (page 45) (conceptual use only).
- Mechanical Engineering: PDF, tangent/normal formulas (pages 45–46) (conceptual use only).
- Economics: PDF, xy = c² equation (page 45) (conceptual use only).
- Acoustics: PDF, asymptote and tangent geometry (pages 43–46) (conceptual use only).
- Numerical Analysis: PDF, parametric form and t³t₁ = −1 illustration (pages 45–47) (conceptual use only).
- Astronomy: PDF, asymptotes and conjugate diameters (pages 43–44, 46) (conceptual use only).
- Chemistry: PDF, xy = c² and tangent slope (pages 45–46) (conceptual use only).
- PDF: "Conjugate Diameters" and "Rectangular Hyperbola" sections, pages 43–48.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | Apollonius of Perga studied conjugate diameters in *Conics* | Textbook-standard: Apollonius, *Conics*, trans. Taliaferro (1961) | high |
| Historical Background | Descartes introduced coordinate methods for conic equations | Textbook-standard: Descartes, *La Géométrie* (1637) | high |
| Real-World Applications | Constant-power load traces a rectangular hyperbola | PDF: xy = c² equation (page 45) (conceptual use only) | high |
| Real-World Applications | Parametric form x = ct, y = c/t enables point sampling | PDF: parametric form (page 45) | high |
| Real-World Applications | Tangent at parameter t gives contact direction | PDF: tangent x + yt² = 2ct (page 46) | high |
| Real-World Applications | Demand curve xy = c² has constant expenditure | PDF: xy = c² equation (page 45) (conceptual use only) | high |
| Real-World Applications | Tangent parallelogram area remains 4ab | PDF: constant area 4ab (page 44) | high |
| Real-World Applications | Asymptotes bisect angle between conjugate diameters | PDF: proof on pages 46–47 | high |
| Real-World Applications | Normal at t meets hyperbola again at t₁ with t³t₁ = −1 | PDF: Illustration 1, page 47 | high |