# Introduction to Rectangular Coordinate System

These study notes cover the fundamentals of the three-dimensional rectangular coordinate system, including coordinate axes, direction cosines, direction ratios, the angle between two lines in space, parallelism and perpendicularity conditions, and the scalar projection of one line segment onto another.

## Table of Contents

1. [Notes](#notes)
2. [Historical Background](#historical-background)
3. [Real-World Applications](#real-world-applications)
4. [Self-Audit](#self-audit)

## Notes

### Overview

Specifying directions in three-dimensional space is essential before deriving equations of planes and straight lines. Direction cosines and direction ratios provide a compact, coordinate-based way to represent orientation without relying solely on visual drawings.

* They standardize how a line's tilt relative to the x-, y-, and z-axes is recorded.
* They allow parallel lines to share the same directional description regardless of displacement.
* They turn geometric tests for perpendicularity and parallelism into algebraic checks.
* They compute the component of one segment along another line's direction.

### Mathematical Foundation

Let X'OX, Y'OY, and Z'OZ be three mutually perpendicular coordinate axes intersecting at the origin O. For a directed line making angles α, β, and γ with the positive x-, y-, and z-axes, its **direction cosines** (D.C.'s) are l = cos α, m = cos β, and n = cos γ.

> l² + m² + n² = 1

Reversing the direction of the line replaces the direction angles with π − α, π − β, and π − γ, changing the signs of the direction cosines. **Direction ratios** (D.R.'s) are any three real numbers a, b, and c proportional to l, m, and n.

> l/a = m/b = n/c = ±1 / √(a² + b² + c²)

For two lines L₁ and L₂ with direction cosines (l₁, m₁, n₁) and (l₂, m₂, n₂) and angle θ between them:

> cos θ = l₁l₂ + m₁m₂ + n₁n₂

In terms of direction ratios (a₁, b₁, c₁) and (a₂, b₂, c₂):

> cos θ = (a₁a₂ + b₁b₂ + c₁c₂) / √((a₁² + b₁² + c₁²)(a₂² + b₂² + c₂²))

### Derivation of the General Method

The PDF does not derive the identity l² + m² + n² = 1 or the angle formula from first principles; it states the proportionality chain linking direction ratios to direction cosines. Below is the algebraic normalization step matching the PDF's notation.

#### From Direction Ratios to Direction Cosines

1. Start from the proportionality of direction cosines (l, m, n) and direction ratios (a, b, c):

> l/a = m/b = n/c = k

2. Express each direction cosine in terms of the scale factor k:

> l = ka,  m = kb,  n = kc

3. Substitute into the normalization relation l² + m² + n² = 1:

> k²(a² + b² + c²) = 1

4. Solve for k and substitute back to obtain the standard conversion formulas:

> l = ±a / √(a² + b² + c²),  m = ±b / √(a² + b² + c²),  n = ±c / √(a² + b² + c²)

#### Line Segment Projection Formula

1. For points P(x₁, y₁, z₁) and Q(x₂, y₂, z₂), the direction ratios of PQ are (x₂ − x₁, y₂ − y₁, z₂ − z₁).
2. Given a target line AB with direction cosines (l, m, n), project each coordinate difference along its corresponding axis cosine and sum:

> Projection of PQ on AB = l(x₂ − x₁) + m(y₂ − y₁) + n(z₂ − z₁)

### Key Observations

| Condition / Representation | Governing Relation | When It Applies |
| --- | --- | --- |
| Direction cosines of a line | l² + m² + n² = 1 | Unit-normalized orientation; parallel lines share the same (l, m, n) |
| Direction ratios of a line | a² + b² + c² ≠ 1 (in general) | Unnormalized proportional triples; two parallel lines have proportional D.R.'s |
| Points P(x₁, y₁, z₁) to Q(x₂, y₂, z₂) | (x₂ − x₁, y₂ − y₁, z₂ − z₁) | Computing D.R.'s of a directed segment before projecting or comparing lines |
| Perpendicular lines (D.C.'s) | l₁l₂ + m₁m₂ + n₁n₂ = 0 | θ = 90° (cos θ = 0) |
| Perpendicular lines (D.R.'s) | a₁a₂ + b₁b₂ + c₁c₂ = 0 | θ = 90° using unnormalized ratios |
| Parallel lines (D.R.'s) | a₁/a₂ = b₁/b₂ = c₁/c₂ | Co-directional or anti-parallel lines in space |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

* Leonhard Euler (1707–1783), "De investigandis formulis integralibus..." (1770) — Formulated direction cosines for spatial axes and rotations in analytic geometry.
* Joseph-Louis Lagrange (1736–1813), Mécanique Analytique (1788) — Systematized orthogonal coordinate transformations and directional projections in mechanics.
* Augustin-Louis Cauchy (1789–1857), Leçons sur les applications du calcul infinitésimal à la géométrie (1826) — Consolidated three-dimensional coordinate geometry and angle relations between lines.

**Sources:**
- Euler, Leonhard, *De investigandis formulis integralibus...* (1770) (textbook-standard; cf. Howard Eves, *An Introduction to the History of Mathematics*; Morris Kline, *Mathematical Thought from Ancient to Modern Times*)
- Lagrange, Joseph-Louis, *Mécanique Analytique* (1788) (textbook-standard; cf. Howard Eves, *An Introduction to the History of Mathematics*; Morris Kline, *Mathematical Thought from Ancient to Modern Times*)
- Cauchy, Augustin-Louis, *Leçons sur les applications du calcul infinitésimal à la géométrie* (1826) (textbook-standard; cf. Morris Kline, *Mathematical Thought from Ancient to Modern Times*; Carl B. Boyer, *A History of Mathematics*)
- PDF: Unit-5, Sections 5.1–5.4 and Suggested Readings (pp. 59–62)

## Real-World Applications

### 1. Signal Processing

* Represents multichannel sensor orientations as unit direction vectors in space.
* Computes directional gain by projecting a ray vector onto a reference axis.
* Checks orthogonality between polarization or subspace basis directions.
* Tracks relative alignment changes when a receiver frame rotates.

**Example:** A sensor array models a beam's alignment using direction cosines and checks whether a noise subspace is orthogonal to a target line via l₁l₂ + m₁m₂ + n₁n₂ = 0.

### 2. Physics

* Resolves forces and velocities along mutually perpendicular Cartesian axes.
* Tests whether two trajectories or field lines meet at a right angle.
* Computes work-like scalar components by projecting displacement segments onto a line.
* Reverses sign conventions when tracking opposite-sense trajectories.

**Example:** A particle moves along segment PQ and its effective travel along reference line AB is evaluated using l(x₂ − x₁) + m(y₂ − y₁) + n(z₂ − z₁).

### 3. Electrical Engineering

* Describes three-phase or three-axis magnetic field directions in Cartesian coordinates.
* Evaluates coupling between orthogonal coil axes using dot-product cosine relations.
* Normalizes uncalibrated probe ratios into unit direction cosines.
* Verifies collinearity of cable routing segments in layout checks.

**Example:** Two busbar runs are checked for collinearity or parallelism by comparing their direction ratios a₁/a₂ = b₁/b₂ = c₁/c₂.

### 4. Computer Graphics

* Stores camera viewing axes and surface normals as normalized direction triplets.
* Converts arbitrary bounding-box edge deltas into unit direction cosines.
* Measures angular separation between light rays and surface normals.
* Projects 3D vertices onto viewing lines during hidden-surface reasoning.

**Example:** A rendering pipeline normalizes an edge vector (a, b, c) into direction cosines using l = ±a / √(a² + b² + c²).

### 5. Mechanical Engineering

* Specifies robotic link axes and joint orientations in 3D workspace frames.
* Checks interference and orthogonality between structural struts and shafts.
* Projects linkage displacements onto actuator axes.
* Reuses direction cosines across parallel guide rails.

**Example:** Two structural members are tested for perpendicularity using a₁a₂ + b₁b₂ + c₁c₂ = 0.

### 6. Economics

* Represents multi-attribute commodity bundles or factor directions in low-dimensional spaces.
* Measures angular similarity between policy or demand vectors via cosine relations.
* Projects observed change vectors onto a benchmark trend direction.
* Separates proportional scaling (direction ratios) from unit-norm profiles (direction cosines).

**Example:** A linear trend segment between two periods is projected onto a reference trajectory using l(x₂ − x₁) + m(y₂ − y₁) + n(z₂ − z₁).

### 7. Acoustics

* Models wave-propagation normals relative to room coordinate axes.
* Evaluates grazing incidence by projecting ray segments onto boundary normals.
* Identifies parallel reflector surfaces using proportional direction ratios.
* Tracks sign reversals when reflections invert propagation sense.

**Example:** Two acoustic rays are compared for angular separation using cos θ = l₁l₂ + m₁m₂ + n₁n₂.

### 8. Numerical Analysis

* Conditions direction vectors before computing angles to reduce scaling mismatches.
* Uses inner products of direction cosines to test numerical orthogonality.
* Projects residual segments onto search directions in geometric solvers.
* Verifies collinearity of sampled nodes in mesh diagnostics.

**Example:** A mesh check tests whether two edge directions are orthogonal using l₁l₂ + m₁m₂ + n₁n₂ = 0.

### 9. Astronomy

* Defines celestial line-of-sight directions in equatorial or Cartesian frames.
* Computes angular separations between star directions using cosine formulas.
* Projects baseline vectors onto a target sightline.
* Normalizes raw coordinate differences into unit direction cosines.

**Example:** Angular separation between two sightlines is written as cos θ = (a₁a₂ + b₁b₂ + c₁c₂) / √((a₁² + b₁² + c₁²)(a₂² + b₂² + c₂²)).

### 10. Surveying and Geophysics

* Records borehole and fault-plane orientations using direction cosines or ratios.
* Checks whether strata lines are parallel or mutually perpendicular.
* Computes throw along a reference fault line by projecting endpoint differences.
* Maintains consistent orientation across parallel survey traverses.

**Example:** A borehole segment PQ is projected onto a reference survey line AB via l(x₂ − x₁) + m(y₂ − y₁) + n(z₂ − z₁).

**Sources:**
- Signal Processing: PDF Sections 5.2–5.3 (conceptual use only)
- Physics: PDF Sections 5.2–5.4 (conceptual use only)
- Electrical Engineering: PDF Sections 5.2–5.3 (conceptual use only)
- Computer Graphics: PDF Sections 5.2–5.3 (conceptual use only)
- Mechanical Engineering: PDF Sections 5.2–5.3 (conceptual use only)
- Economics: PDF Sections 5.2–5.4 (conceptual use only)
- Acoustics: PDF Sections 5.2–5.3 (conceptual use only)
- Numerical Analysis: PDF Sections 5.2–5.4 (conceptual use only)
- Astronomy: PDF Sections 5.2–5.3 (conceptual use only)
- Surveying and Geophysics: PDF Sections 5.2–5.4 (conceptual use only)
- PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62)

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
| --- | --- | --- | --- |
| Historical Background | Euler (1707–1783), De investigandis formulis integralibus... (1770) — direction cosines | Euler, Leonhard, *De investigandis formulis integralibus...* (1770) (textbook-standard) | high |
| Historical Background | Lagrange (1736–1813), Mécanique Analytique (1788) — orthogonal coordinate transformations | Lagrange, Joseph-Louis, *Mécanique Analytique* (1788) (textbook-standard) | high |
| Historical Background | Cauchy (1789–1857), Leçons sur les applications du calcul infinitésimal à la géométrie (1826) — 3D coordinate geometry | Cauchy, Augustin-Louis, *Leçons sur les applications du calcul infinitésimal à la géométrie* (1826) (textbook-standard) | high |
| Real-World Applications | l₁l₂ + m₁m₂ + n₁n₂ = 0 | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |
| Real-World Applications | l(x₂ − x₁) + m(y₂ − y₁) + n(z₂ − z₁) | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |
| Real-World Applications | a₁/a₂ = b₁/b₂ = c₁/c₂ | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |
| Real-World Applications | l = ±a / √(a² + b² + c²) | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |
| Real-World Applications | a₁a₂ + b₁b₂ + c₁c₂ = 0 | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |
| Real-World Applications | cos θ = l₁l₂ + m₁m₂ + n₁n₂ | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |
| Real-World Applications | cos θ = (a₁a₂ + b₁b₂ + c₁c₂) / √((a₁² + b₁² + c₁²)(a₂² + b₂² + c₂²)) | PDF: Unit-5, Sections 5.1–5.4 (pp. 59–62) | high |