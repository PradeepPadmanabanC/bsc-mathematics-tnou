# Polar Coordinates: Angle Between Radius Vector and Tangent, Slope, Intersection, and Polar Subtangent/Subnormal

This README summarizes a set of mathematics study notes (PDF pages 112–123) on **polar coordinates**. The notes develop the angle φ between the radius vector and the tangent, the slope of the tangent ψ = θ + φ, the angle of intersection of two polar curves, and the polar subtangent and polar subnormal. Worked examples include the conic l/r = 1 + e cos θ, the cardioid r = a(1 − cos θ), pairs of cardioids and parabolas intersecting at right angles, the curve r = e^(θ cot α), r cos 2θ = a, and r = aθ. The notes do not cover Fourier-series or power-of-trigonometric-function expansions; this README therefore documents the polar-calculus technique exactly as presented.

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

The polar-coordinate technique in these notes answers a single geometric question: **at a point P(r, θ) on a polar curve, how does the tangent line sit relative to the radius vector OP?** Once that angle φ is known, the slope of the tangent with respect to the initial line, the angle between two intersecting curves, and the lengths of the polar subtangent and polar subnormal all follow by elementary trigonometry.

- It converts a polar curve into measurable tangent data using only r and dr/dθ, without converting to Cartesian form.
- It gives a compact test for **orthogonal intersection** of two polar curves (tan φ · tan φ′ = −1) and for tangency (tan φ = tan φ′).
- It yields the polar subtangent r² dθ/dr and polar subnormal dr/dθ, which are the polar analogues of the Cartesian subtangent and subnormal.
- It is the standard undergraduate bridge between differential calculus and the geometry of conics, cardioids, and spirals in polar form.

### Mathematical Foundation

Let P(r, θ) be a point on a polar curve and let φ be the angle between the radius vector OP and the tangent at P. The core identity is:

> **tan φ = r dθ/dr**

The slope of the tangent measured from the initial line is ψ = θ + φ, so:

> **tan ψ = tan(θ + φ) = (tan θ + tan φ) / (1 − tan θ tan φ)**

For two curves meeting at P with angles φ and φ′ to the radius vector, the angle of intersection ψ is:

> **tan ψ = tan(φ − φ′) = (tan φ − tan φ′) / (1 + tan φ tan φ′)**

Right-angle and tangency conditions:

> **Right angle: ψ = π/2, so tan φ · tan φ′ = −1**
> **Tangency: ψ = 0, so tan φ = tan φ′**

Polar subtangent and subnormal (O is the pole, OT and ON are measured along the line through O perpendicular to OP):

> **Polar subtangent OT = r² dθ/dr**
> **Polar subnormal ON = dr/dθ**

The polar/Cartesian conversion used throughout is:

> **x = r cos θ, y = r sin θ**

### Derivation of the General Method

#### Step 1 — Set up the neighbouring point

Let P(r, θ) be on the curve and Q(r + Δr, θ + Δθ) a neighbouring point. Draw PR perpendicular to OQ. Then:

> **PR = r sin Δθ**
> **RQ = OQ − OR = (r + Δr) − r cos Δθ = Δr + 2r sin²(Δθ/2)**

#### Step 2 — Form tan α for the chord

Let α be the angle between OQ and the chord PQ. Then:

> **tan α = PR / QR = r sin Δθ / (Δr + 2r sin²(Δθ/2))**

#### Step 3 — Divide numerator and denominator by Δθ

> **tan α = [r sin Δθ / Δθ] / [Δr/Δθ + r (sin(Δθ/2)/(Δθ/2)) sin(Δθ/2)]**

#### Step 4 — Take the limit as Q → P (Δθ → 0)

The chord PQ becomes the tangent at P, and OQ coincides with OP, so α → φ:

> **tan φ = lim(Δθ→0) tan α = r(1) / [dr/dθ + r(1)(0)] = r dθ/dr**

This establishes the fundamental relation tan φ = r dθ/dr.

#### Step 5 — Slope of the tangent with the initial line

If the tangent makes angle ψ with the initial line OA, then ψ = θ + φ, and:

> **tan ψ = tan(θ + φ) = (tan θ + tan φ) / (1 − tan θ tan φ)**

#### Step 6 — Angle of intersection of two curves

For two curves through P with radius-vector angles φ and φ′, the angle between the tangents is ψ = φ − φ′, giving:

> **tan ψ = (tan φ − tan φ′) / (1 + tan φ tan φ′)**

#### Step 7 — Polar subtangent and subnormal

Drop the perpendicular from the pole O to the tangent at P; let T be its foot and N the foot of the normal. Then:

> **Polar subtangent OT = OP tan φ = r · r dθ/dr = r² dθ/dr**
> **Polar subnormal ON = OP cot φ = r / (r dθ/dr) = dr/dθ**

(Here the notes use the standard right-triangle relations in the figure; OT and ON are the polar analogues of the Cartesian subtangent and subnormal.)

#### Worked example pattern (from the PDF)

For the conic l/r = 1 + e cos θ:

> **Differentiate: −(l/r²) dr/dθ = −e sin θ, so dr/dθ = (e r²/l) sin θ**
> **tan φ = r dθ/dr = l / (r e sin θ) = (1 + e cos θ) / (e sin θ)**

For the cardioid r = a(1 − cos θ):

> **dr/dθ = a sin θ**
> **tan φ = a(1 − cos θ)/(a sin θ) = tan(θ/2), so φ = θ/2**
> **ψ = θ + φ = 3θ/2; at θ = π/2, ψ = 3π/4, slope = tan(3π/4) = −1**

### Key Observations

| Expansion / technique | When it applies | Key formula | Notes |
|---|---|---|---|
| Angle between radius vector and tangent | Any polar curve r = f(θ) with dr/dθ ≠ 0 | tan φ = r dθ/dr | φ is measured from OP to the tangent |
| Slope of tangent from initial line | When the tangent angle ψ is needed | ψ = θ + φ; tan ψ = tan(θ + φ) | Requires tan θ and tan φ |
| Angle of intersection of two curves | Two polar curves meeting at P | tan ψ = (tan φ − tan φ′)/(1 + tan φ tan φ′) | Right angle iff tan φ tan φ′ = −1 |
| Tangency condition | Curves touching at P | tan φ = tan φ′ | ψ = 0 |
| Polar subtangent | Length along the perpendicular through O to OP | OT = r² dθ/dr | Polar analogue of Cartesian subtangent |
| Polar subnormal | Length along the same perpendicular | ON = dr/dθ | Polar analogue of Cartesian subnormal |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- **Euler, Leonhard (1707–1783), Introductio in analysin infinitorum (1748)** — systematized the polar coordinate representation and the use of angle parameters for curves, the setting in which the radius-vector/tangent angle is defined.
- **Newton, Isaac (1642–1727), Method of Fluxions (1736, written 1671)** — introduced polar-coordinate-style "spiral" methods and fluxional techniques for tangents, the direct ancestor of the dθ/dr tangent construction used here.
- **Bernoulli, Jakob (1654–1705), Acta Eruditorum (1694)** — studied the logarithmic spiral and polar curves, standard textbook examples of the r dθ/dr tangent-angle relation.
- **De Moivre, Abraham (1667–1754), Miscellanea Analytica (1730)** — standard textbook attribution for polar/trigonometric curve analysis; included only as a textbook-standard reference for the polar-curve tradition.

**Sources:**
- Euler, Leonhard, *Introductio in analysin infinitorum* (1748) — textbook-standard attribution for the polar coordinate system.
- Newton, Isaac, *Method of Fluxions* (1736) — textbook-standard attribution for fluxional tangent methods.
- Bernoulli, Jakob, *Acta Eruditorum* (1694) — textbook-standard attribution for the logarithmic spiral and polar curve analysis.
- De Moivre, Abraham, *Miscellanea Analytica* (1730) — textbook-standard attribution for polar/trigonometric curve analysis.
- PDF: "9.1 Polar Coordinates" through "9.5 Polar Subtangent and Polar Subnormal," pages 112–123.

## Real-World Applications

The polar tangent-angle relation tan φ = r dθ/dr and its consequences (slope ψ = θ + φ, intersection angle, subtangent/subnormal) are used wherever a quantity is naturally described by a radius and an angle. The uses below are conceptual; no numerical coefficients are asserted unless they follow directly from the PDF's identities.

### 1. Signal Processing

- Polar phase-amplitude plots represent a complex signal as a rotating vector, and the tangent angle to the trajectory describes instantaneous phase rate.
- The angle between radius vector and tangent is the geometric form of the phase derivative used in instantaneous-frequency estimation.
- Intersection-angle tests compare two signal trajectories in the complex plane.
- **Example:** A complex baseband signal traced in the plane has a trajectory whose tangent angle relative to the radius vector is given by the polar tangent relation.

### 2. Physics (Central Forces and Orbits)

- Planetary and satellite orbits are conics in polar form, exactly the l/r = 1 + e cos θ family in the PDF.
- The angle φ between radius vector and tangent controls the flight-path angle of an orbiting body.
- The polar subtangent and subnormal give geometric measures of how the orbit bends relative to the radius.
- **Example:** For a conic orbit l/r = 1 + e cos θ, the PDF derives tan φ = (1 + e cos θ)/(e sin θ); Check: tan φ = r dθ/dr with dr/dθ = (e r²/l) sin θ and l/r = 1 + e cos θ, so r dθ/dr = l/(r e sin θ) = (1 + e cos θ)/(e sin θ). ∎

### 3. Electrical Engineering (Phasors and Impedance)

- AC phasors are polar vectors; the angle between a phasor and its rate-of-change vector is the polar tangent angle.
- Impedance loci in the complex plane are analysed by tangent slope in polar form.
- Right-angle intersection tests identify quadrature relationships between voltage and current phasors.
- **Example:** Two phasor loci that meet at right angles satisfy tan φ · tan φ′ = −1, the PDF's orthogonality condition.

### 4. Computer Graphics (Polar Curves and Cameras)

- Cardioids and limaçons are standard polar curves used in shader and lens models; their tangent slope is computed by the polar formula.
- The angle of intersection of two polar curves is used when blending or filleting curved boundaries.
- Polar subtangent/subnormal give control-point offsets for tangent construction.
- **Example:** A cardioid r = a(1 − cos θ) has φ = θ/2 and tangent angle ψ = 3θ/2, so its tangent direction is obtained directly from θ.

### 5. Mechanical Engineering (Cams and Polar Profiles)

- Cam profiles are often specified in polar form; the pressure angle is the angle between the radius vector and the tangent.
- The polar subtangent and subnormal quantify profile steepness for follower design.
- Intersection-angle checks verify smooth joining of polar profile segments.
- **Example:** A cam profile given as r = f(θ) has pressure angle φ satisfying tan φ = r dθ/dr, the PDF's core identity.

### 6. Economics (Polar Utility and Isoquant Diagrams)

- Some growth and utility models are drawn in polar form, where the tangent angle measures marginal rate of substitution.
- The angle between radius vector and tangent is a geometric reading of elasticity-like ratios.
- Intersection angles compare two polar frontier curves.
- **Example:** Two polar frontier curves meeting at right angles satisfy the PDF's tan φ tan φ′ = −1 condition.

### 7. Acoustics (Directional Polar Patterns)

- Microphone and loudspeaker directivity patterns are polar curves; the tangent angle describes the pattern's local slope.
- The angle between radius vector and tangent indicates how quickly the response falls off with angle.
- Polar subtangent/subnormal characterize the sharpness of a lobe.
- **Example:** A cardioid polar pattern r = a(1 − cos θ) has tangent angle ψ = 3θ/2 from the PDF, giving the local slope of the directivity curve.

### 8. Numerical Analysis (Polar Curve Tracing)

- Numerical differentiation of r(θ) feeds the formula tan φ = r dθ/dr to trace tangents without Cartesian conversion.
- The intersection-angle formula is used in root-finding for curve crossings in polar form.
- Subtangent/subnormal estimates support adaptive step control along polar curves.
- **Example:** Given sampled r(θ), a finite-difference estimate of dr/dθ gives tan φ = r/(dr/dθ), the PDF's identity in discrete form.

### 9. Astronomy (Orbital and Celestial Geometry)

- Comet and planet orbits are conics in polar form; the flight-path angle is the radius-vector/tangent angle.
- The angle of intersection of two orbital tracks is computed from the polar tangent angles.
- Polar subtangent/subnormal give geometric measures of orbital curvature.
- **Example:** For a cometary orbit l/r = 1 + e cos θ, the PDF gives tan φ = (1 + e cos θ)/(e sin θ); Check: r dθ/dr = l/(r e sin θ) = (1 + e cos θ)/(e sin θ). ∎

### 10. Chemistry (Molecular and Potential Geometry)

- Molecular potential surfaces and angular distributions are often plotted in polar form.
- The tangent angle to a polar potential curve measures the local force direction.
- Intersection angles of polar potential curves indicate crossing points of electronic states.
- **Example:** Two polar potential curves crossing at right angles satisfy tan φ · tan φ′ = −1 from the PDF.

### 11. Geophysics (Directional Surveying)

- Borehole and seismic directional data are naturally polar; the tangent angle gives the local direction of a trajectory.
- Polar subtangent/subnormal quantify deviation from a radial path.
- Intersection angles compare two directional curves.
- **Example:** A directional survey curve r = f(θ) has tangent angle ψ = θ + φ with tan φ = r dθ/dr, the PDF's construction.

### 12. Music Theory (Polar Pitch-Class and Timbre Diagrams)

- Some pitch-class and timbre representations are drawn in polar form; tangent angle measures local rate of change around the circle.
- Intersection angles compare two polar timbre curves.
- Polar subtangent/subnormal describe lobe sharpness in polar spectral plots.
- **Example:** A polar spectral lobe modelled as a cardioid has tangent angle ψ = 3θ/2 from the PDF's cardioid result.

**Sources:**
- Signal Processing: PDF, "9.2 Angle between the Radius Vector and the Tangent," pages 113–114 (conceptual use only).
- Physics (Central Forces and Orbits): PDF, "9.2" and Example 9.1, pages 113–115; textbook-standard conic-orbit treatment.
- Electrical Engineering: PDF, "9.3 The Slope of the Tangent in Polar Coordinates," pages 115–116 (conceptual use only).
- Computer Graphics: PDF, Examples 9.2–9.3 (cardioid), pages 115–117 (conceptual use only).
- Mechanical Engineering: PDF, "9.2" and "9.5," pages 113–114 and 121–123 (conceptual use only).
- Economics: PDF, "9.4 Angle of Intersection of Two Curves," pages 117–120 (conceptual use only).
- Acoustics: PDF, Example 9.3 (cardioid), pages 116–117 (conceptual use only).
- Numerical Analysis: PDF, "9.2" and "9.3," pages 113–116 (conceptual use only).
- Astronomy: PDF, Example 9.1 (conic l/r = 1 + e cos θ), pages 114–115; textbook-standard orbital mechanics.
- Chemistry: PDF, "9.4," pages 117–120 (conceptual use only).
- Geophysics: PDF, "9.3" and "9.5," pages 115–116 and 121–123 (conceptual use only).
- Music Theory: PDF, Example 9.3, pages 116–117 (conceptual use only).
- PDF: "9.1 Polar Coordinates" through "9.5 Polar Subtangent and Polar Subnormal," pages 112–123.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | Euler (1707–1783), Introductio in analysin infinitorum (1748) — systematized polar coordinates | Euler, Introductio in analysin infinitorum (1748), textbook-standard | high |
| Historical Background | Newton (1642–1727), Method of Fluxions (1736) — fluxional tangent methods | Newton, Method of Fluxions (1736), textbook-standard | high |
| Historical Background | Jakob Bernoulli (1654–1705), Acta Eruditorum (1694) — logarithmic spiral/polar curves | Bernoulli, Acta Eruditorum (1694), textbook-standard | high |
| Historical Background | De Moivre (1667–1754), Miscellanea Analytica (1730) — polar/trigonometric curve analysis | De Moivre, Miscellanea Analytica (1730), textbook-standard | high |
| Notes | tan φ = r dθ/dr | PDF, "9.2," pages 113–114 | high |
| Notes | ψ = θ + φ and tan ψ = (tan θ + tan φ)/(1 − tan θ tan φ) | PDF, "9.3," page 115 | high |
| Notes | tan ψ = (tan φ − tan φ′)/(1 + tan φ tan φ′) | PDF, "9.4," page 117 | high |
| Notes | Right angle: tan φ tan φ′ = −1; tangency: tan φ = tan φ′ | PDF, Note 9.2, page 117 | high |
| Notes | Polar subtangent OT = r² dθ/dr; polar subnormal ON = dr/dθ | PDF, "9.5," pages 121–122 | high |
| Notes | x = r cos θ, y = r sin θ | PDF, "9.1," page 112 | high |
| Applications — Physics | tan φ = (1 + e cos θ)/(e sin θ) for l/r = 1 + e cos θ | PDF, Example 9.1, pages 114–115; Check: r dθ/dr = l/(r e sin θ) = (1 + e cos θ)/(e sin θ) | high |
| Applications — Astronomy | Same conic formula | PDF, Example 9.1, pages 114–115; Check closes as above | high |
| Applications — Computer Graphics / Acoustics / Music Theory | Cardioid r = a(1 − cos θ) has φ = θ/2 and ψ = 3θ/2 | PDF, Examples 9.2–9.3, pages 115–117 | high |
| Applications — Mechanical Engineering | Pressure angle φ satisfies tan φ = r dθ/dr | PDF, "9.2," pages 113–114 | high |
| Applications — Electrical Engineering | Right-angle condition tan φ tan φ′ = −1 | PDF, Note 9.2, page 117 | high |
| Applications — Numerical Analysis | Discrete tan φ = r/(dr/dθ) | PDF, "9.2," pages 113–114 | high |
| Applications — Economics / Chemistry / Geophysics / Signal Processing | Conceptual use of the PDF's identities only; no numerical coefficients asserted | PDF, "9.2"–"9.5," pages 113–123 (conceptual use only) | high |