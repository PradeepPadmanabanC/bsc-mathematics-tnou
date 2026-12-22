# Conic Sections: Parabola — Study Notes

This README summarizes a set of undergraduate mathematics study notes on **conic sections**, with a detailed focus on the **parabola**. The notes begin with the focus–directrix definition of a conic and the classification of conics by eccentricity e (parabola for e = 1, ellipse for e < 1, hyperbola for e > 1). They then derive the standard equation y² = 4ax, the length of the latus rectum, and the tracing of the curve. The remaining sections develop the condition for a line to be tangent to the parabola, the number of tangents from a point, perpendicular tangents and their loci, the equations of the tangent and normal in Cartesian and parametric form, the chord of contact, and the parametric representation (at², 2at).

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

The **parabola** is the conic with eccentricity e = 1 — the locus of a point whose distance from a fixed point (the focus) equals its perpendicular distance from a fixed line (the directrix). The notes build the whole theory of the parabola from this single distance condition, and the technique matters for several reasons:

- It converts a geometric distance condition into a **second-degree equation** in x and y, showing that every conic is a quadratic curve.
- It yields the **standard form y² = 4ax**, from which the vertex, focus, directrix, and latus rectum can be read off directly.
- It produces a complete toolkit of **tangent, normal, and chord-of-contact equations** in both Cartesian and parametric form.
- It demonstrates the **parametric representation (at², 2at)**, which simplifies chord, tangent, and normal problems to algebra in the single parameter t.

### Mathematical Foundation

**Definition of a conic (focus–directrix property).** If P is any point on the conic, S is the focus, and PM is the perpendicular from P to the directrix, then:

> SP / PM = e

where e is the **eccentricity**. The conic is a parabola when e = 1, an ellipse when e < 1, and a hyperbola when e > 1.

**General second-degree form.** With focus S(x₁, y₁) and directrix lx + my + n = 0, squaring the distance condition gives:

> (x − x₁)² + (y − y₁)² = e² (lx + my + n)² / (l² + m²)

which expands to the general second-degree equation:

> ax² + 2hxy + by² + 2gx + 2fy + c = 0

**Standard parabola.** For the parabola with focus S(a, 0) and directrix x + a = 0:

> y² = 4ax

**Length of the latus rectum.** Since SL = LM′ = SX = 2a, the latus rectum is:

> LL′ = 4a

**Tangent condition.** The line y = mx + c is tangent to y² = 4ax exactly when:

> c = a/m

so every tangent has the form:

> y = mx + a/m

with point of contact (a/m², 2a/m).

**Tangent and normal at (x₁, y₁).** Using dy/dx = 2a/y:

> Tangent: yy₁ = 2a(x + x₁)

> Normal: xy₁ + 2ay = 2ay₁ + y₁x₁

**Parametric form.** The point (at², 2at) lies on y² = 4ax; t is the **parameter**.

> Tangent at t: yt = x + at²

> Normal at t: y + xt = 2at + at³

> Chord joining t₁ and t₂: y(t₁ + t₂) = 2x + 2at₁t₂

**Chord of contact** from P(x₁, y₁):

> yy₁ = 2a(x + x₁)

**Point of intersection of tangents at t₁ and t₂:**

> (at₁t₂, a(t₁ + t₂))

### Derivation of the General Method

#### For the standard parabola y² = 4ax

Let S be the focus and l the directrix. For the parabola SP/PM = 1. Draw SX perpendicular to the directrix and bisect SX at A, with SA = AX = a. Take A as origin, AS as the x-axis, and AY perpendicular to AS as the y-axis. Then S = (a, 0), and for P(x, y):

> PM = NX = NA + AX = x + a

Since SP/PM = 1:

> SP² = PM²

> (x − a)² + y² = (x + a)²

> y² = (x + a)² − (x − a)²

> y² = 4ax

#### Condition for a line to be tangent

Solve y = mx + c with y² = 4ax:

> (mx + c)² = 4ax

> m²x² + 2(mc − 2a)x + c² = 0

For tangency the roots are equal, so the discriminant vanishes:

> 4(mc − 2a)² = 4m²c²

> c = a/m

Substituting back gives (mx − a/m)² = 0, so the point of contact is (a/m², 2a/m).

#### Tangent at (x₁, y₁) by first principles

For P(x₁, y₁) and Q(x₂, y₂) on the parabola:

> y₁² = 4ax₁, y₂² = 4ax₂

The chord slope is:

> (y₁ − y₂)/(x₁ − x₂) = 4a/(y₁ + y₂)

Letting Q tend to P (so y₂ → y₁) gives the tangent slope 2a/y₁:

> y − y₁ = (2a/y₁)(x − x₁)

> yy₁ = 2a(x + x₁)

#### Chord of contact

Let tangents at Q(x₂, y₂) and R(x₃, y₃) pass through P(x₁, y₁). Then:

> y₁y₂ = 2a(x₁ + x₂)

> y₁y₃ = 2a(x₁ + x₃)

Both Q and R therefore lie on the line:

> yy₁ = 2a(x + x₁)

which is the chord of contact.

#### Parametric chord, tangent, and normal

For points (at₁², 2at₁) and (at₂², 2at₂), the chord slope is:

> (2at₁ − 2at₂)/(at₁² − at₂²) = 2/(t₁ + t₂)

which gives:

> y(t₁ + t₂) = 2x + 2at₁t₂

Setting t₁ = t₂ = t gives the tangent yt = x + at². Differentiating y² = 4ax gives dy/dx = 2a/y = 1/t at (at², 2at), and the normal slope is −t:

> y − 2at = −t(x − at²)

> y + xt = 2at + at³

### Key Observations

| Expansion / Result | Form | When it applies |
|---|---|---|
| Focus–directrix definition | SP/PM = e | Any conic; e = 1 gives the parabola |
| Standard parabola | y² = 4ax | Vertex at origin, axis along x-axis, focus (a, 0) |
| Tangent in slope form | y = mx + a/m | Line of slope m tangent to y² = 4ax |
| Tangent at (x₁, y₁) | yy₁ = 2a(x + x₁) | Point (x₁, y₁) lies on the parabola |
| Normal at (x₁, y₁) | xy₁ + 2ay = 2ay₁ + y₁x₁ | Point (x₁, y₁) lies on the parabola |
| Chord of contact | yy₁ = 2a(x + x₁) | Tangents drawn from external point (x₁, y₁) |
| Parametric tangent | yt = x + at² | Point (at², 2at) on the parabola |
| Parametric normal | y + xt = 2at + at³ | Point (at², 2at) on the parabola |
| Chord joining t₁, t₂ | y(t₁ + t₂) = 2x + 2at₁t₂ | Two distinct parameters t₁, t₂ |
| Intersection of tangents | (at₁t₂, a(t₁ + t₂)) | Tangents at parameters t₁ and t₂ |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

Apollonius of Perga (c. 262–190 BCE), *Conics* — systematic study of the conic sections, including the parabola, ellipse, and hyperbola, and the origin of the names for these curves.

René Descartes (1596–1650), *La Géométrie* (1637) — introduced coordinate methods that allow curves such as the parabola to be written as algebraic equations in x and y.

Gottfried Wilhelm Leibniz (1646–1716), *Nova Methodus pro Maximis et Minimis* (1684) — published the differential calculus used to obtain tangent and normal slopes by differentiation.

**Sources:**
- Apollonius of Perga, *Conics* (c. 200 BCE), as summarized in standard histories of Greek mathematics (textbook-standard).
- René Descartes, *La Géométrie* (1637), as summarized in standard histories of analytic geometry (textbook-standard).
- Gottfried Wilhelm Leibniz, "Nova Methodus pro Maximis et Minimis," *Acta Eruditorum* (1684), as summarized in standard histories of calculus (textbook-standard).
- PDF: Sections 1.1–1.13 (pages 1–10), including the focus–directrix definition, standard form, tangent/normal derivations, and parametric representation.

## Real-World Applications

1. **Signal Processing**
   - Parabolic phase and group-delay models are used to describe chirp-like signals and dispersive channels.
   - The quadratic form y² = 4ax is a standard model for the instantaneous amplitude–phase relation in FM demodulation.
   - Parametric tangent and chord formulas simplify piecewise-linear approximations of curved signal trajectories.
   - **Example:** A parabolic phase trajectory modelled as a quadratic curve is approximated locally by its tangent line, using the tangent-at-t form yt = x + at².

2. **Physics (Projectile Motion)**
   - Under uniform gravity, a projectile's path is a parabola, and the focus–directrix property gives a geometric reading of the trajectory.
   - The tangent at a point gives the instantaneous velocity direction along the path.
   - The normal line gives the direction of the normal force or of a perpendicular impact.
   - **Example:** A projectile path is modelled as y² = 4ax locally, and the velocity direction at a point is obtained from the tangent yy₁ = 2a(x + x₁).

3. **Electrical Engineering (Reflectors and Antennas)**
   - Parabolic reflectors use the focus property: rays parallel to the axis reflect through the focus.
   - The tangent and normal at a point determine the reflection geometry on the dish surface.
   - The latus rectum gives a characteristic aperture width for the reflector.
   - **Example:** A parabolic dish surface is modelled as y² = 4ax, and the normal at a point fixes the local reflection direction.

4. **Computer Graphics**
   - Parabolic arcs are used as quadratic Bézier segments because the parametric form (at², 2at) is a polynomial in t.
   - Tangent and normal vectors for shading are computed from the parametric derivatives.
   - Chord-of-contact and tangent intersection formulas help build control-point constructions.
   - **Example:** A quadratic Bézier segment is written parametrically as (at², 2at), so its tangent direction is obtained from yt = x + at².

5. **Mechanical Engineering (Parabolic Springs and Cams)**
   - Parabolic profiles are used in leaf springs and cam contours for smooth force–deflection behaviour.
   - The tangent condition c = a/m identifies the slope at which a straight follower line touches the profile.
   - The normal equation gives the contact force direction.
   - **Example:** A cam profile approximated by y² = 4ax is touched by a straight follower whose slope satisfies c = a/m.

6. **Economics (Parabolic Cost and Utility Models)**
   - Quadratic cost and utility functions are parabolic in shape, with the vertex representing an optimum.
   - The tangent line gives the marginal rate at a given output level.
   - The chord of contact concept parallels supporting hyperplanes in optimization.
   - **Example:** A quadratic cost curve modelled as a parabola has its marginal cost at a point given by the tangent slope 2a/y₁.

7. **Acoustics (Parabolic Microphones and Reflectors)**
   - Parabolic reflectors concentrate incoming plane waves at the focus.
   - The focus–directrix property guarantees equal path length from a wavefront to the focus.
   - The normal at each surface point fixes the local reflection law.
   - **Example:** A parabolic microphone dish is modelled as y² = 4ax, with the focus at (a, 0) collecting parallel sound rays.

8. **Numerical Analysis**
   - Parabolic interpolation (three-point quadratic fit) is a standard root-finding and optimization step.
   - The tangent and chord formulas are the geometric basis of Newton and secant-type iterations.
   - Parametric quadratic forms give stable polynomial evaluation in t.
   - **Example:** A quadratic interpolant through three points is treated as a parabola whose tangent at t gives the local derivative estimate.

9. **Astronomy (Parabolic Orbits and Telescope Mirrors)**
   - Parabolic orbits are the limiting case of elliptical orbits with eccentricity e = 1.
   - Parabolic telescope mirrors use the focus property to bring parallel starlight to a single focus.
   - The latus rectum characterizes the mirror's aperture.
   - **Example:** A parabolic mirror modelled as y² = 4ax focuses parallel light at (a, 0), using the focus–directrix property.

10. **Chemistry and Geophysics (Parabolic Fits)**
    - Parabolic fits are used for potential-energy surfaces near equilibrium and for seismic travel-time curves.
    - The vertex gives the equilibrium or minimum-travel-time point.
    - Tangent slopes give local gradients such as force or apparent velocity.
    - **Example:** A potential-energy curve near equilibrium is modelled as a parabola, with the tangent slope giving the local force gradient.

**Sources:**
- Signal processing: PDF Section 1.12 (parametric tangent/normal, pages 8–9) — conceptual use only.
- Physics: PDF Sections 1.3–1.9 (standard parabola and tangent, pages 2–6) — conceptual use only.
- Electrical engineering: PDF Sections 1.3 and 1.9 (focus property and normal, pages 2, 6–7) — conceptual use only.
- Computer graphics: PDF Section 1.11 (parametric representation, page 8) — conceptual use only.
- Mechanical engineering: PDF Section 1.6 (tangent condition c = a/m, pages 4–5) — conceptual use only.
- Economics: PDF Sections 1.3 and 1.9 (parabola and tangent slope, pages 2, 6–7) — conceptual use only.
- Acoustics: PDF Sections 1.1 and 1.3 (focus–directrix property, pages 1–2) — conceptual use only.
- Numerical analysis: PDF Sections 1.9 and 1.11 (tangent/chord and parametric forms, pages 6–8) — conceptual use only.
- Astronomy: PDF Sections 1.1 and 1.4 (eccentricity classification and latus rectum, pages 1–3) — conceptual use only.
- Chemistry and geophysics: PDF Sections 1.3 and 1.9 (parabolic model and tangent slope, pages 2, 6–7) — conceptual use only.
- PDF: Sections 1.1–1.13 (pages 1–10), where the parabola, tangent, normal, and parametric techniques are demonstrated.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | Apollonius of Perga (c. 262–190 BCE), *Conics* — systematic study of conic sections and naming of parabola, ellipse, hyperbola | Apollonius, *Conics* (textbook-standard) | high |
| Historical Background | René Descartes (1596–1650), *La Géométrie* (1637) — coordinate methods for algebraic curves | Descartes, *La Géométrie* (1637) (textbook-standard) | high |
| Historical Background | Gottfried Wilhelm Leibniz (1646–1716), *Nova Methodus* (1684) — differential calculus for tangent slopes | Leibniz, *Acta Eruditorum* (1684) (textbook-standard) | high |
| Real-World Applications | Example: parabolic phase trajectory approximated by tangent yt = x + at² | PDF Section 1.12 (parametric tangent, pages 8–9) | high |
| Real-World Applications | Example: projectile velocity direction from tangent yy₁ = 2a(x + x₁) | PDF Section 1.9 (tangent equation, pages 6–7) | high |
| Real-World Applications | Example: parabolic dish normal fixes reflection direction | PDF Section 1.9 (normal equation, page 7) | high |
| Real-World Applications | Example: quadratic Bézier segment (at², 2at) with tangent yt = x + at² | PDF Section 1.11–1.12 (parametric form, pages 8–9) | high |
| Real-World Applications | Example: cam follower slope satisfies c = a/m | PDF Section 1.6 (tangent condition, pages 4–5) | high |
| Real-World Applications | Example: marginal cost from tangent slope 2a/y₁ | PDF Section 1.9 (tangent slope, pages 6–7) | high |
| Real-World Applications | Example: parabolic microphone focus at (a, 0) | PDF Section 1.3 (focus (a, 0), page 2) | high |
| Real-World Applications | Example: quadratic interpolant tangent gives derivative estimate | PDF Section 1.9 (tangent equation, pages 6–7) | high |
| Real-World Applications | Example: parabolic mirror focuses parallel light at (a, 0) | PDF Section 1.3 (focus (a, 0), page 2) | high |
| Real-World Applications | Example: potential-energy parabola tangent slope gives force gradient | PDF Section 1.9 (tangent slope, pages 6–7) | high |

# Ellipses and Hyperbolas: Focus–Directrix Properties, Tangent Conditions, and the Director Circle

This set of study notes covers the analytic geometry of the **ellipse** and introduces the **hyperbola** through the focus–directrix definition. The ellipse portion derives the focal-distance sum equal to the major axis, establishes the inside/on/outside position test, defines the auxiliary circle, and derives the tangency condition c² = a²m² + b², the tangent and normal equations, the chord of contact, and the **director circle** x² + y² = a² + b². The final pages derive the standard hyperbola x²/a² − y²/b² = 1 from the focus–directrix property.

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

The notes develop the ellipse from its focus–directrix definition and then treat tangents, normals, and the hyperbola. This technique matters because:

- The focus–directrix ratio SP/PM = e converts a geometric locus condition into an algebraic equation in x and y.
- The focal-distance identities SP = a − ex₁ and S′P = a + ex₁ give the constant sum 2a, which is the defining property of the ellipse.
- The discriminant condition for a line y = mx + c to touch the ellipse yields c² = a²m² + b², the basis for all tangent problems.
- The same focus–directrix method, with e > 1, produces the standard hyperbola x²/a² − y²/b² = 1.

### Mathematical Foundation

The ellipse in standard form, with centre at the origin:

> x²/a² + y²/b² = 1, where b² = a²(1 − e²) and e < 1.

The focus–directrix property:

> SP/PM = e, equivalently SP² = e²·PM².

The focal-distance identities for P(x₁, y₁) on the ellipse:

> SP = e·PM = a − ex₁

> S′P = e·PM′ = a + ex₁

The sum of focal distances:

> SP + S′P = 2a = length of the major axis.

The position test for a point (x₁, y₁):

> x₁²/a² + y₁²/b² − 1 is negative (inside), zero (on), or positive (outside).

The auxiliary circle relation, where P′ is the point on the auxiliary circle above P:

> PN/P′N = b/a, and PN² : P′N² = b² : a².

The tangency condition for y = mx + c:

> c² = a²m² + b².

The tangent in slope form:

> y = mx + √(a²m² + b²).

The tangent at (x₁, y₁):

> xx₁/a² + yy₁/b² = 1.

The normal at (x₁, y₁):

> a²x/x₁ − b²y/y₁ = a² − b².

The chord of contact from (x₁, y₁):

> xx₁/a² + yy₁/b² = 1.

The director circle (locus of intersection of perpendicular tangents):

> x² + y² = a² + b².

The hyperbola in standard form, with e > 1:

> x²/a² − y²/b² = 1, where b² = a²(e² − 1).

### Derivation of the General Method

#### For the focal-distance sum

Let P(x₁, y₁) lie on the ellipse with focus S and directrix line l. Draw PM perpendicular to the directrix and PM′ to the other directrix. By the focus–directrix property:

> SP = e·PM

> S′P = e·PM′

Adding:

> SP + S′P = e(PM + PM′) = e(NX + NX′)

Using the directrix positions CX = a/e and CX′ = −a/e, with CN = x₁:

> = e[(a/e − x₁) + (a/e + x₁)]

> = e·(2a/e) = 2a

> = length of the major axis ∎

Individually this gives the two observations:

> SP = a − ex₁

> S′P = a + ex₁

#### For the position of a point

Let P be on the ellipse and Q(x′, y′) a point on the ordinate PN. Since QN < PN:

> QN²/b² < PN²/b²

> y′²/b² < 1 − x′²/a²

> x′²/a² + y′²/b² < 1

So Q is inside. Reversing the inequality gives the outside case, and equality gives the on-ellipse case.

#### For the auxiliary circle

The circle on the major axis as diameter is the auxiliary circle. For P on the ellipse and P′ its corresponding point on the circle:

> PN² = AN·A′N = P′N² (by the right-angle property |A′P′A| = 90°)

Hence:

> PN² : P′N² = b² : a²

> PN/P′N = b/a

This ratio is a second definition of the ellipse: the locus of points dividing perpendiculars from a circle in the fixed ratio b/a.

#### For the tangency condition

Substitute y = mx + c into x²/a² + y²/b² = 1:

> b²x² + a²(mx + c)² = a²b²

> x²(b² + a²m²) + 2cma²x + a²(c² − b²) = 0

Tangency means the two x-values coincide, so the discriminant is zero:

> 4a⁴m²c² − 4(a²m² + b²)·a²(c² − b²) = 0

> a²m²c² − (a²m² + b²)(c² − b²) = 0

> b²c² = a²m²b² + b⁴

> c² = a²m² + b² ∎

#### For the director circle

Any tangent is y = mx + √(a²m² + b²). If it passes through (x₁, y₁):

> (y₁ − mx₁)² = a²m² + b²

> m²(x₁² − a²) − 2mx₁y₁ + (y₁² − b²) = 0

This quadratic in m has two roots m₁, m₂, so two tangents pass through a given point. Perpendicular tangents satisfy m₁m₂ = −1:

> (y₁² − b²)/(x₁² − a²) = −1

> x₁² + y₁² = a² + b² ∎

The locus is the director circle, centre (0, 0), radius √(a² + b²).

#### For the tangent and normal at (x₁, y₁)

Differentiate x²/a² + y²/b² = 1:

> 2x/a² + (2y/b²)(dy/dx) = 0

> dy/dx = −b²x/(a²y)

At (x₁, y₁):

> slope = −b²x₁/(a²y₁)

Tangent:

> y − y₁ = [−b²x₁/(a²y₁)](x − x₁)

> a²yy₁ + b²xx₁ = b²x₁² + a²y₁²

Dividing by a²b² and using x₁²/a² + y₁²/b² = 1:

> xx₁/a² + yy₁/b² = 1 ∎

Normal slope is the negative reciprocal:

> a²y₁/(b²x₁)

> y − y₁ = [a²y₁/(b²x₁)](x − x₁)

> a²x/x₁ − b²y/y₁ = a² − b² ∎

#### For the chord of contact

Let Q(x₂, y₂) and R(x₃, y₃) be the points of contact of tangents from P(x₁, y₁). The tangents at Q and R are:

> xx₂/a² + yy₂/b² = 1

> xx₃/a² + yy₃/b² = 1

Both pass through P(x₁, y₁):

> x₁x₂/a² + y₁y₂/b² = 1

> x₁x₃/a² + y₁y₃/b² = 1

So the chord of contact QR has equation:

> xx₁/a² + yy₁/b² = 1 ∎

#### For the hyperbola

Divide SX internally and externally in the ratio e : 1 with e > 1, giving points A and A′ with AA′ = 2a and midpoint C. From SA = e·AX and SA′ = e·A′X:

> SA + SA′ = e(AX + A′X) ⇒ 2CS = e·2a ⇒ CS = ae

> SA′ − SA = e(A′X − AX) ⇒ 2a = e·2CX ⇒ CX = a/e

With CS as x-axis and S at (ae, 0), for P(x, y) on the curve:

> SP² = e²·PM²

> (x − ae)² + y² = e²(x − a/e)²

> x² − 2aex + a²e² + y² = e²x² − 2aex + a²

> x²(e² − 1) − y² = a²(e² − 1)

> x²/a² − y²/[a²(e² − 1)] = 1

> x²/a² − y²/b² = 1, where b² = a²(e² − 1) ∎

### Key Observations

| Expansion / Technique | Condition | Result | Notes |
|---|---|---|---|
| Focus–directrix definition | SP/PM = e | Locus equation | e < 1 gives ellipse; e > 1 gives hyperbola |
| Focal-distance sum | P on ellipse | SP + S′P = 2a | Individual: SP = a − ex₁, S′P = a + ex₁ |
| Position test | Point (x₁, y₁) | x₁²/a² + y₁²/b² − 1 sign | Negative inside, zero on, positive outside |
| Auxiliary circle | Ordinate through P | PN/P′N = b/a | Circle on major axis as diameter |
| Tangency condition | y = mx + c tangent | c² = a²m² + b² | Discriminant = 0 |
| Tangent at (x₁, y₁) | P on ellipse | xx₁/a² + yy₁/b² = 1 | Derived from dy/dx |
| Normal at (x₁, y₁) | P on ellipse | a²x/x₁ − b²y/y₁ = a² − b² | Negative reciprocal slope |
| Chord of contact | External point (x₁, y₁) | xx₁/a² + yy₁/b² = 1 | Joins the two contact points |
| Director circle | Perpendicular tangents | x² + y² = a² + b² | Locus of intersection, radius √(a² + b²) |
| Hyperbola | e > 1 | x²/a² − y²/b² = 1, b² = a²(e² − 1) | Two branches, no real y-axis intersection |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- **Apollonius of Perga (c. 262–190 BCE), Conics (c. 200 BCE)** — systematized the study of the ellipse, parabola, and hyperbola as sections of a cone and gave the names still used today.

- **René Descartes (1596–1650), La Géométrie (1637)** — introduced coordinate methods that let locus conditions such as the focus–directrix ratio be written as algebraic equations in x and y.

- **Leonhard Euler (1707–1783), Introductio in analysin infinitorum (1748)** — treated conic sections through second-degree equations and consolidated the algebraic classification of the ellipse and hyperbola.

**Sources:**
- Apollonius of Perga, *Conics* (c. 200 BCE) — textbook-standard attribution for the naming and conic-section treatment of the ellipse and hyperbola.
- René Descartes, *La Géométrie* (1637) — textbook-standard attribution for the coordinate-algebraic method used to convert locus conditions into equations.
- Leonhard Euler, *Introductio in analysin infinitorum* (1748) — textbook-standard attribution for the algebraic treatment of second-degree curves.
- PDF: Pages 22–30 (focal-distance sum, position test, auxiliary circle, tangency condition, tangent/normal, chord of contact, director circle, standard hyperbola).

## Real-World Applications

1. **Orbital mechanics and astronomy**
   - Kepler's laws describe planetary orbits as ellipses with the Sun at one focus.
   - The constant focal-distance sum underlies the equal-area and period relations of orbits.
   - The focus–directrix eccentricity classifies orbits as ellipses (e < 1) or hyperbolas (e > 1).
   - **Example:** A comet on a hyperbolic trajectory (e > 1) is modelled by the standard hyperbola of these notes, with the Sun at one focus.

2. **Acoustics and architectural design**
   - Elliptical halls exploit the constant focal-distance sum so sound from one focus reaches the other with equal path length.
   - The auxiliary circle relation PN/P′N = b/a gives a construction ratio for elliptical profiles.
   - The director circle describes the locus of perpendicular tangent directions useful in reflector layout.
   - **Example:** A "whispering gallery" with an elliptical ceiling carries a whisper from one focus to the other.

3. **Optics and reflector design**
   - A ray from one focus of an elliptical mirror reflects to the other focus because the path length is constant.
   - Hyperbolic mirrors are used in Cassegrain-type telescope designs, exploiting the hyperbola's two branches.
   - Tangent and normal equations give the surface slope at any point for ray tracing.
   - **Example:** A searchlight with an elliptical reflector concentrates light from a source at one focus toward the other.

4. **Mechanical engineering and gear design**
   - Elliptical gears produce non-uniform angular velocity, used in quick-return mechanisms.
   - The tangent slope −b²x₁/(a²y₁) gives the contact-point slope for a cam or gear profile.
   - The normal equation a²x/x₁ − b²y/y₁ = a² − b² defines the pressure-line direction.
   - **Example:** An elliptical gear pair converts uniform rotation into a varying output speed.

5. **Civil and structural engineering**
   - Elliptical arches distribute load along a curve described by x²/a² + y²/b² = 1.
   - The position test classifies points inside, on, or outside an elliptical cross-section for stress analysis.
   - The tangency condition c² = a²m² + b² checks whether a straight member is tangent to an elliptical boundary.
   - **Example:** An elliptical tunnel lining is checked for clearance using the inside/outside position test.

6. **Computer graphics and CAD**
   - Ellipses are rendered from the implicit equation x²/a² + y²/b² = 1 or parametrically via the auxiliary circle.
   - The auxiliary-circle ratio PN/P′N = b/a converts circular points into ellipse points efficiently.
   - Tangent and normal formulas give smooth shading normals along an elliptical curve.
   - **Example:** A CAD tool draws an ellipse by scaling the ordinates of an auxiliary circle by b/a.

7. **Signal processing and communications**
   - Elliptic filters use elliptical magnitude responses whose pole-zero geometry follows conic equations.
   - The director circle's perpendicular-tangent condition appears in quadrature and phase relationships.
   - The hyperbola x²/a² − y²/b² = 1 models constant time-difference loci in hyperbolic navigation.
   - **Example:** A hyperbolic positioning system locates a receiver at the intersection of two hyperbolas.

8. **Physics and particle dynamics**
   - Central-force orbits are conic sections; bound orbits are ellipses with the force centre at a focus.
   - The focal-distance identities give the energy–eccentricity relation for Kepler orbits.
   - Hyperbolic trajectories describe scattering of charged particles past a repulsive centre.
   - **Example:** An alpha particle scattered by a nucleus follows a hyperbolic path described by x²/a² − y²/b² = 1.

9. **Economics and optimization**
   - Elliptical constraint sets x²/a² + y²/b² ≤ 1 model bounded resource or utility regions.
   - The tangency condition c² = a²m² + b² identifies supporting lines to an elliptical constraint.
   - The position test checks feasibility of a point against an elliptical budget boundary.
   - **Example:** A firm's feasible output set bounded by an ellipse is checked with the inside/outside test.

10. **Numerical analysis and geometry software**
    - The position test gives a cheap sign check for point-in-ellipse queries.
    - The tangent and normal formulas provide closed-form derivatives for Newton-type root finding on conics.
    - The chord-of-contact equation gives the polar line used in projective-geometry algorithms.
    - **Example:** A geometry library answers "is this point inside the ellipse?" by evaluating x²/a² + y²/b² − 1.

**Sources:**
- Orbital mechanics and astronomy: PDF pp. 22–23 (focal-distance sum, focus–directrix definition); textbook-standard conic-orbit attribution (Apollonius, *Conics*).
- Acoustics and architectural design: PDF p. 23 (auxiliary circle, focal-distance sum); PDF p. 26 (director circle).
- Optics and reflector design: PDF pp. 27–28 (tangent and normal equations); PDF p. 30 (standard hyperbola).
- Mechanical engineering and gear design: PDF pp. 27–28 (tangent slope, normal equation).
- Civil and structural engineering: PDF pp. 22–23 (position test, tangency condition).
- Computer graphics and CAD: PDF p. 23 (auxiliary circle ratio); PDF pp. 27–28 (tangent/normal).
- Signal processing and communications: PDF p. 26 (director circle); PDF p. 30 (hyperbola) — conceptual use only.
- Physics and particle dynamics: PDF pp. 22–23 (focal-distance identities); PDF p. 30 (hyperbola) — conceptual use only.
- Economics and optimization: PDF pp. 22–23 (position test, tangency condition) — conceptual use only.
- Numerical analysis and geometry software: PDF pp. 22–23 (position test); PDF p. 28 (chord of contact) — conceptual use only.
- PDF: Pages 22–30 (all derivations and illustrations cited above).

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | Apollonius of Perga, Conics (c. 200 BCE) named and systematized conic sections | Textbook-standard; Sources: Apollonius, Conics | high |
| Historical Background | Descartes, La Géométrie (1637) introduced coordinate methods for locus equations | Textbook-standard; Sources: Descartes, La Géométrie | high |
| Historical Background | Euler, Introductio (1748) treated conics via second-degree equations | Textbook-standard; Sources: Euler, Introductio | high |
| Applications 1 | Hyperbolic trajectory modelled by x²/a² − y²/b² = 1 | PDF p. 30; Sources: PDF pp. 22–30 | high |
| Applications 1 | Focal-distance sum underlies Kepler orbit properties | PDF pp. 22–23; Sources: PDF pp. 22–30 | high |
| Applications 2 | Constant focal-distance sum gives equal path length between foci | PDF p. 22; Sources: PDF pp. 22–30 | high |
| Applications 2 | Auxiliary circle ratio PN/P′N = b/a | PDF p. 23; Sources: PDF pp. 22–30 | high |
| Applications 3 | Elliptical mirror reflects one focus to the other via constant path length | PDF p. 22 (conceptual); textbook-standard optics | high |
| Applications 3 | Tangent slope −b²x₁/(a²y₁) gives surface slope | PDF p. 27; Sources: PDF pp. 22–30 | high |
| Applications 4 | Tangent slope −b²x₁/(a²y₁) and normal equation | PDF pp. 27–28; Sources: PDF pp. 22–30 | high |
| Applications 5 | Position test x²/a² + y²/b² − 1 sign | PDF pp. 22–23; Sources: PDF pp. 22–30 | high |
| Applications 5 | Tangency condition c² = a²m² + b² | PDF pp. 24–25; Sources: PDF pp. 22–30 | high |
| Applications 6 | Auxiliary-circle ratio converts circular points to ellipse points | PDF p. 23; Sources: PDF pp. 22–30 | high |
| Applications 7 | Director circle perpendicular-tangent condition | PDF p. 26; Sources: PDF pp. 22–30 | high |
| Applications 8 | Hyperbolic path for scattering | PDF p. 30 (conceptual); Sources: PDF pp. 22–30 | high |
| Applications 9 | Tangency condition identifies supporting lines to elliptical constraint | PDF pp. 24–25 (conceptual); Sources: PDF pp. 22–30 | high |
| Applications 10 | Position test for point-in-ellipse query | PDF pp. 22–23; Sources: PDF pp. 22–30 | high |
| Applications 10 | Chord-of-contact equation xx₁/a² + yy₁/b² = 1 | PDF p. 28; Sources: PDF pp. 22–30 | high |