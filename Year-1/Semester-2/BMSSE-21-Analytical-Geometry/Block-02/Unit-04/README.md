# Polar Equations of Conic

These study notes (Unit-4, pages 49–57) derive and analyze the polar equation of a conic section with respect to a focus as the pole and the perpendicular to the directrix as the initial line, covering classification by eccentricity, chords, tangents, normals, asymptotes, polars, tangency conditions, focal-chord loci, and director loci.

## Table of Contents

1. [Notes](#notes)
2. [Historical Background](#historical-background)
3. [Real-World Applications](#real-world-applications)
4. [Self-Audit](#self-audit)

## Notes

### Overview

Representing a **conic section** in polar coordinates centered at a focus simplifies geometric properties that depend on radial distance and angle from a focal point. In these notes, the focus-directrix definition is converted directly into a single unified equation parameterized by **eccentricity** (e) and **semi-latus rectum** (l).

* Unifies circles, parabolas, ellipses, and hyperbolas under one polar relation.
* Exploits symmetry about the initial line (cos(-θ) = cos θ) to reduce curve tracing to θ ∈ [0, π].
* Makes chord, tangent, normal, and asymptote equations algebraic in 1/r and trigonometric terms.
* Supports locus proofs for polars, focal-chord tangents, and director curves.

### Mathematical Foundation

Let S be the focus (pole), SX be the initial line perpendicular to the directrix, P(r, θ) be a point on the conic, e be the eccentricity, and l be the semi-latus rectum.

> SP / PM = e

> l / r = 1 + e cos θ

> l / r = 1 + e cos(θ - α) (when the axis is inclined at angle α to the initial line)

### Derivation of the General Method

#### From Focus-Directrix Property to Polar Form

> SP = e · PM

> PM = NX = SX - SN

> r = e(l/e - r cos θ)

> r = l - e r cos θ

> r(1 + e cos θ) = l

> l / r = 1 + e cos θ

#### Chord, Tangent, Normal, and Asymptote Equations

* **Chord joining vectorial angles α - β and α + β**: Using the ansatz l / r = A cos θ + B cos(θ - α) and substituting both endpoints into the conic equation yields A = e and B = sec β:

> l / r = e cos θ + sec β cos(θ - α)

* **Tangent at vectorial angle α**: Setting β = 0 in the chord formula gives the tangent relation used in the notes' illustrations:

> l / r = e cos θ + cos(θ - α)

* **Asymptotes (e > 1)**: Imposing the point-at-infinity condition 0 = 1 + e cos α (so cos α = -1/e in standard sign convention; the notes write cos α = 1/e in their intermediate step) and substituting into the expanded tangent form leads to:

> l / r = (e - 1/e) cos θ ± √(1 - 1/e²) sin θ

#### Polar of a Point and Tangency Condition

* **Tangency condition**: Matching l / r = A cos θ + B sin θ with l / r = (e + cos α) cos θ + sin α sin θ and eliminating α gives:

> (A - e)² + B² = 1

* **Polar of P(r₁, θ₁)**: Evaluating the chord-of-contact relation at P(r₁, θ₁) yields the polar equation in the notes' notation:

> (l / r - e cos θ)(l / r₁ - e cos θ₁) = cos(θ - θ₁)

### Key Observations

| Eccentricity / Condition | Polar Form / Relation | Conic / Geometric Outcome |
| --- | --- | --- |
| e = 0 | r = l | Circle of radius l centered at the pole |
| e = 1 | l / r = 1 + cos θ | Parabola (1 + cos θ varies from 2 to 0 as θ goes from 0 to π) |
| e < 1 | l / r = 1 + e cos θ | Closed ellipse symmetric about the initial line |
| e > 1 | l / r = 1 + e cos θ | Hyperbola with real asymptotes |
| Tangent line l / r = A cos θ + B sin θ | (A - e)² + B² = 1 | Condition for tangency to the conic |
| Extremities of a focal chord (α and α + π) | l / r₁ = e cos θ₁ | Locus of tangent intersection is the corresponding directrix |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

* Apollonius of Perga (c. 262 BCE – c. 190 BCE), Conics (classical antiquity) — systematized the geometric theory of conic sections and their diameters, tangents, and asymptotes.
* Johannes Kepler (1571–1630), Astronomia Nova (1609) — formulated planetary motion using conic trajectories with the Sun at a focus.
* Leonhard Euler (1707–1783), Introductio in analysin infinitorum (1748) — developed analytic and polar coordinate treatments of curves and trigonometric functions.

**Sources:**
- Apollonius of Perga, Conics; textbook-standard (Heath, *A Treatise on Conic Sections*; Coolidge, *A History of the Conic Sections and Quadric Surfaces*)
- Johannes Kepler, Astronomia Nova (1609); textbook-standard (Goldstein, *Classical Mechanics*; Bate, Mueller, & White, *Fundamentals of Astrodynamics*)
- Leonhard Euler, Introductio in analysin infinitorum (1748); textbook-standard (Boyer, *A History of Mathematics*; Coolidge, *A History of the Conic Sections and Quadric Surfaces*)
- PDF: Unit-4 Polar Equations of Conic (pp. 49–57); Suggested Readings: S.G. Venkatachalapathy, *Analytical Geometry (2 Dimension and 3 Dimension)*, Margham Publications

## Real-World Applications

1. **Astronomy and Astrodynamics**
   * Models bound and escape trajectories around a central attracting body using a focal polar frame.
   * Distinguishes circular, elliptical, parabolic, and hyperbolic paths directly from eccentricity.
   * Relates periapsis and apoapsis distances to the semi-latus rectum and eccentricity.
   * Supports geometric checks of line-of-sight tangents relative to a focal origin.
   * **Example:** An orbital path described by l / r = 1 + e cos θ represents a closed ellipse when e < 1.
   * Check: Substituting e < 1 into Case 3 of the PDF notes (l / r = 1 + e cos θ) yields a closed curve symmetric about the initial line.

2. **Signal Processing**
   * Represents radial-angular gain envelopes in polar beamformers using focal conic curves.
   * Supports symmetry-based reduction of angular sweeps over half-periods.
   * Frames thresholded polar contours as conic loci in design specifications.
   * Separates directional main-lobe behavior from asymptotic side-lobe directions.
   * **Example:** A directional polar gain contour modeled as l / r = 1 + e cos θ exhibits symmetry across θ = 0.

3. **Electrical Engineering**
   * Visualizes Smith-chart-like or polar locus constraints where impedance parameters satisfy quadratic relations.
   * Captures boundary conditions for reflection or matching lines using tangency criteria.
   * Organizes antenna radiation patterns by angular symmetry relative to a reference axis.
   * Assists in interpreting asymptotic decay directions in polar transfer plots.
   * **Example:** A polar locus constraint matching l / r = A cos θ + B sin θ to a conic envelope obeys (A - e)² + B² = 1.
   * Check: From Illustration 3 of the PDF, equating coefficients gives A - e = cos α and B = sin α, so (A - e)² + B² = cos²α + sin²α = 1.

4. **Computer Graphics**
   * Evaluates ray-conic intersections and tangent lines directly in polar coordinates.
   * Uses symmetry about the initial line to halve sampling work for procedural curves.
   * Computes polar-pole duality for clipping and projective construction tasks.
   * Tracks asymptotic directions for infinite-extent curve rendering.
   * **Example:** Rendering a conic tangent at vectorial angle α uses l / r = e cos θ + cos(θ - α) as a reference line.
   * Check: Illustration 1 of the PDF sets β = 0 in the chord formula to obtain l / r = e cos θ + cos(θ - α).

5. **Mechanical Engineering**
   * Describes cam profiles and linkage envelopes where clearance is governed by tangency conditions.
   * Uses focal polar coordinates to analyze force lines relative to a pivot.
   * Tracks extreme contact points along chords between moving components.
   * Separates bounded return motion from unbounded guide paths via eccentricity.
   * **Example:** A cam-follower contact locus traced by tangents at opposite ends of a focal chord aligns with the directrix.

6. **Acoustics**
   * Models wavefront normals and grazing rays in curved reflectors using polar conic geometry.
   * Exploits axial symmetry to simplify acoustic radiation measurements.
   * Identifies asymptotic propagation angles for open flaring horns.
   * Connects source-to-receiver chords with local reflection tangents.
   * **Example:** Grazing acoustic rays tangent to a hyperbolic reflector approach the asymptote directions given by e > 1.

7. **Optics**
   * Characterizes focusing surfaces with a shared focal pole and directrix reference.
   * Relates normal lines to local surface curvature at a given angle.
   * Uses polar duality to map points to conjugate lines in optical layout checks.
   * Evaluates off-axis tilt by shifting the polar angle to θ - α.
   * **Example:** An inclined optical axis rotated by α is written in the PDF as l / r = 1 + e cos(θ - α).
   * Check: Section 4.1 of the PDF explicitly states l / r = 1 + e cos(θ - α) for an axis inclined at angle α.

8. **Numerical Analysis**
   * Tests root-finding and curve-tracing solvers on parameterized polar equations with known singularities.
   * Verifies symmetry preservation in discrete angular quadrature schemes.
   * Benchmarks asymptotic behavior as r grows large near zeros of 1 + e cos θ.
   * Checks algebraic elimination routines using chord-to-tangent limiting cases.
   * **Example:** Evaluating l / r = 1 + e cos θ near e = 1 stresses numerical stability where the denominator approaches zero.

9. **Geophysics**
   * Represents ray-path approximations in layered media using polar angle coordinates from a source.
   * Classifies refracted or turning trajectories by eccentricity-like curvature parameters.
   * Uses symmetry assumptions to reduce two-dimensional seismic profile checks.
   * Tracks asymptotic emergence angles for deep diving rays.
   * **Example:** A symmetric seismic ray envelope in polar coordinates is inspected over θ ∈ [0, π] using cos(-θ) = cos θ.

10. **Navigation and Surveying**
    * Organizes range-bearing fixes around a beacon acting as the polar pole.
    * Uses chord equations to relate two observed bearings on a reference locus.
    * Applies tangent lines to define clearance boundaries around hazards.
    * Converts tilted reference headings via angular offsets.
    * **Example:** Two bearings separated on a focal chord yield a locus whose tangent intersections lie on the directrix.

**Sources:**
- Astronomy and Astrodynamics: PDF, Section 4.1 (pp. 50–51) (conceptual use only)
- Signal Processing: PDF, Section 4.1 (pp. 50–51) (conceptual use only)
- Electrical Engineering: PDF, Illustration 3 (pp. 54–55)
- Computer Graphics: PDF, Illustration 1 & 2 (pp. 52–54)
- Mechanical Engineering: PDF, Illustration 4 & 5 (pp. 55–56) (conceptual use only)
- Acoustics: PDF, Asymptotes & Section 4.1 (pp. 50, 53–54) (conceptual use only)
- Optics: PDF, Section 4.1 (p. 50)
- Numerical Analysis: PDF, Section 4.1 Case 2 (p. 51) (conceptual use only)
- Geophysics: PDF, Section 4.1 (pp. 50–51) (conceptual use only)
- Navigation and Surveying: PDF, Illustration 4 (p. 55) (conceptual use only)
- PDF: Unit-4 Polar Equations of Conic (pp. 49–57)

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
| --- | --- | --- | --- |
| Historical Background | Apollonius of Perga (c. 262 BCE – c. 190 BCE), Conics — systematized conic sections | Apollonius of Perga, Conics; textbook-standard | high |
| Historical Background | Johannes Kepler (1571–1630), Astronomia Nova (1609) — planetary motion with focus | Johannes Kepler, Astronomia Nova (1609); textbook-standard | high |
| Historical Background | Leonhard Euler (1707–1783), Introductio in analysin infinitorum (1748) — analytic/polar curves | Leonhard Euler, Introductio in analysin infinitorum (1748); textbook-standard | high |
| Real-World Applications | Example formula: l / r = 1 + e cos θ (e < 1 ellipse) | Astronomy and Astrodynamics: PDF, Section 4.1 (pp. 50–51) | high |
| Real-World Applications | Example formula: l / r = 1 + e cos θ (symmetry) | Signal Processing: PDF, Section 4.1 (pp. 50–51) | high |
| Real-World Applications | Example formula: (A - e)² + B² = 1 | Electrical Engineering: PDF, Illustration 3 (pp. 54–55) | high |
| Real-World Applications | Example formula: l / r = e cos θ + cos(θ - α) | Computer Graphics: PDF, Illustration 1 & 2 (pp. 52–54) | high |
| Real-World Applications | Example formula: l / r = 1 + e cos(θ - α) | Optics: PDF, Section 4.1 (p. 50) | high |
| Real-World Applications | Example formula: l / r = 1 + e cos θ (e = 1 limit) | Numerical Analysis: PDF, Section 4.1 Case 2 (p. 51) | high |