# Equations of a Plane in Three-Dimensional Space

These study notes cover the analytical geometry of **planes** in a three-dimensional rectangular coordinate system. Starting from the geometric definition of a plane and the general first-degree equation in x, y, and z, the notes present standard formulations—including point-normal, intercept, three-point determinant, normal form, and intersection-of-planes forms—along with distance formulas, angle calculations, worked illustrations (such as reflections and feet of perpendiculars), and practice exercises.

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

Understanding how to represent a **plane** algebraically is fundamental in three-dimensional analytical geometry. Rather than working strictly with visual sketches, converting geometric conditions into linear equations makes spatial problems systematic and solvable through algebra and determinants.

- It establishes a direct correspondence between flat three-dimensional surfaces and first-degree linear equations in x, y, and z.
- It uses **direction ratios (D.R.s)** and **direction cosines** of a normal line to measure angles, test perpendicularity, and enforce parallelism between planes and lines.
- It provides determinant and parameter-elimination methods to construct unique planes from geometric constraints (points, lines, intersections, and perpendiculars).
- It yields exact algebraic formulas for perpendicular distances, feet of perpendiculars, mirror reflections, and separations between parallel planes.

### Mathematical Foundation

A **plane** is a surface such that the straight line joining any two points on it lies completely within the surface. This characteristic property distinguishes a plane from all other surfaces.

- **General Equation of a Plane:** Every first-degree equation in x, y, and z represents a plane, provided a, b, and c are not all zero:

> **ax + by + cz + d = 0**

- **Plane Passing Through a Given Point P(x₁, y₁, z₁):**

> **a(x − x₁) + b(y − y₁) + c(z − z₁) = 0**

- **Intercept Form:** For a plane cutting the x-, y-, and z-axes at intercepts a, b, and c respectively:

> **x/a + y/b + z/c = 1**

- **Normal Form:** Where ρ is the length of the perpendicular from the origin to the plane, and cos α, cos θ, cos γ are the direction cosines of that perpendicular line (using the PDF's notation):

> **x cos α + y cos θ + z cos γ = ρ**

- **Length of the Perpendicular from the Origin O to ax + by + cz + d = 0:**

> **ρ = −d / √(a² + b² + c²)**

- **Length of the Perpendicular from Any Point P(x₁, y₁, z₁) to ax + by + cz + d = 0:**

> **ρ = ±(ax₁ + by₁ + cz₁ + d) / √(a² + b² + c²)**

- **Distance Between Two Parallel Planes P₁: ax + by + cz + d₁ = 0 and P₂: ax + by + cz + d₂ = 0:**

> **d = |d₁ − d₂| / √(a² + b² + c²)**

- **Angle θ Between Two Planes a₁x + b₁y + c₁z + d₁ = 0 and a₂x + b₂y + c₂z + d₂ = 0:**

> **cos θ = ±(a₁a₂ + b₁b₂ + c₁c₂) / [√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²)]**

### Derivation of the General Method

#### Plane Passing Through Three Points A(x₁, y₁, z₁), B(x₂, y₂, z₂), and C(x₃, y₃, z₃)

Start with the general equation of a plane passing through A(x₁, y₁, z₁):

> a(x − x₁) + b(y − y₁) + c(z − z₁) = 0

Because the plane also passes through B(x₂, y₂, z₂) and C(x₃, y₃, z₃), their coordinates must satisfy this equation:

> a(x₂ − x₁) + b(y₂ − y₁) + c(z₂ − z₁) = 0
> a(x₃ − x₁) + b(y₃ − y₁) + c(z₃ − z₁) = 0

This forms a homogeneous system of three linear equations in the non-trivial unknowns (a, b, c). For a non-zero normal vector (a, b, c) to exist, the determinant of the coefficient matrix must vanish:

> **det | x − x₁   y − y₁   z − z₁ | = 0**
> **    | x₂ − x₁  y₂ − y₁  z₂ − z₁ |**
> **    | x₃ − x₁  y₃ − y₁  z₃ − z₁ |**

*Note on the PDF:* In Illustration 5, the final boxed result contains a minor typographical error (`2x + 3y + 4y − 7 = 0` instead of `2x + 3y + 4z − 7 = 0`).

#### Plane Through the Intersection of Two Planes

Consider two intersecting planes given by:

> P₁: a₁x + b₁y + c₁z + d₁ = 0
> P₂: a₂x + b₂y + c₂z + d₂ = 0

Any linear combination of the two equations with a real parameter k gives:

> **(a₁x + b₁y + c₁z + d₁) + k(a₂x + b₂y + c₂z + d₂) = 0**

Any point (x₀, y₀, z₀) lying on the line of intersection satisfies both P₁ = 0 and P₂ = 0 simultaneously, so it yields 0 + k(0) = 0. Thus, the equation represents a family of planes passing through the intersection line of P₁ and P₂, and k is determined by applying one additional condition (such as passing through a given point, being perpendicular to another plane, or being parallel to a line or axis).

*(Note: The PDF displays identical coefficients a, b, c in Section 6.8 as a typographical simplification, whereas Illustrations 13–15 correctly apply distinct coefficients for P₁ and P₂.)*

#### Cross-Multiplication Method for Finding Normal Direction Ratios

When a plane passes through a known point P(x₁, y₁, z₁) and satisfies two linear orthogonality conditions on its normal (a, b, c):

> a₁a + b₁b + c₁c = 0
> a₂a + b₂b + c₂c = 0

The rule of cross multiplication solves for the ratios a : b : c:

> **a / (b₁c₂ − b₂c₁) = b / (c₁a₂ − c₂a₁) = c / (a₁b₂ − a₂b₁) = k**

Substituting a = k(b₁c₂ − b₂c₁), b = k(c₁a₂ − c₂a₁), and c = k(a₁b₂ − a₂b₁) into a(x − x₁) + b(y − y₁) + c(z − z₁) = 0 and dividing out the common factor k yields the unique plane equation.

#### Foot of the Perpendicular and Mirror Image

To find the **foot of the perpendicular** N(x₁, y₁, z₁) from an external point P(x₀, y₀, z₀) to ax + by + cz + d = 0:

1. Since PN is parallel to the plane's normal (a, b, c), write the symmetric form:

> (x₁ − x₀)/a = (y₁ − y₀)/b = (z₁ − z₀)/c = k

2. Express x₁ = ak + x₀, y₁ = bk + y₀, and z₁ = ck + z₀ in terms of k.
3. Substitute into the plane equation ax₁ + by₁ + cz₁ + d = 0 and solve for k.
4. Back-substitute k to obtain N(x₁, y₁, z₁).

To find the **image (reflection)** B(x₁, y₁, z₁) of A(x₀, y₀, z₀) across the plane:

1. Use the same normal-line parameterization for AB.
2. Require that the midpoint L((x₁ + x₀)/2, (y₁ + y₀)/2, (z₁ + z₀)/2) lies on the plane.
3. Solve for k and back-substitute to obtain B(x₁, y₁, z₁).

### Key Observations

| Form / Task | Required Information | Governing Equation / Condition |
| :--- | :--- | :--- |
| General Form | Coefficients a, b, c (not all zero) and constant d | ax + by + cz + d = 0 |
| Point-Normal Form | One point (x₁, y₁, z₁) and normal D.R.s (a, b, c) | a(x − x₁) + b(y − y₁) + c(z − z₁) = 0 |
| Intercept Form | Axis intercepts a, b, c | x/a + y/b + z/c = 1 |
| Three-Point Form | Three non-collinear points | 3×3 determinant = 0 |
| Normal Form | Origin distance ρ and normal direction cosines | x cos α + y cos θ + z cos γ = ρ |
| Parallel Plane | Reference plane ax + by + cz + d = 0 and a point | ax + by + cz + k = 0 |
| Perpendicular Planes | Normal D.R.s (a₁, b₁, c₁) and (a₂, b₂, c₂) | a₁a₂ + b₁b₂ + c₁c₂ = 0 |
| Parallel Planes Distance | Common normal (a, b, c) and constants d₁, d₂ | d = \|d₁ − d₂\| / √(a² + b² + c²) |
| Family Through Intersection | Two planes P₁ = 0, P₂ = 0 and one extra constraint | P₁ + kP₂ = 0 |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- **René Descartes** (1596–1650), *La Géométrie* (1637) — Introduced the algebraic representation of geometric curves and surfaces using coordinate equations.
- **Pierre de Fermat** (1607–1665), *Ad locos planos et solidos isagoge* (1636, published 1679) — Independently formulated coordinate geometry relating linear equations to geometric loci.
- **Leonhard Euler** (1707–1783), *Introductio in analysin infinitorum* (1748) — Systematized three-dimensional analytic geometry, including the general linear equation of a plane in x, y, and z.

**Sources:**
- Boyer, C. B., & Merzbach, U. C., *A History of Mathematics* (textbook-standard)
- Kline, M., *Mathematical Thought from Ancient to Modern Times* (textbook-standard)
- PDF: Unit 6, Sections 6.1–6.9 (pp. 64–75)

## Real-World Applications

1. **Computer Graphics and 3D Rendering**
   - Defining flat polygonal mesh faces and surface normals for shading and lighting calculations.
   - Computing ray-plane intersections for ray tracing and shadow casting.
   - Applying mirror reflections across flat surfaces using the image-of-a-point construction.
   - **Example:** Finding the mirror reflection B of a light source A across a flat glass plane uses the midpoint condition on the plane equation.

2. **Computer-Aided Design (CAD) and Solid Modeling**
   - Representing flat faces, cross-sections, and datum planes of mechanical parts.
   - Constructing new planes through intersections of existing faces.
   - Checking parallelism and orthogonality between machined surfaces via normal direction ratios.
   - **Example:** Modeling a bevel plane passing through the intersection line of two perpendicular faces uses the family equation P₁ + kP₂ = 0.

3. **Robotics and Collision Detection**
   - Defining flat obstacle walls and boundary planes in a robot's workspace.
   - Calculating shortest perpendicular clearance from a sensor or end-effector point to a wall.
   - Verifying whether planar gripper jaws are parallel before grasping an object.
   - **Example:** The shortest clearance distance from a point P(x₁, y₁, z₁) to a wall ax + by + cz + d = 0 is computed directly via ρ = ±(ax₁ + by₁ + cz₁ + d) / √(a² + b² + c²).
   - Check: Directly matches Section 6.7 of the PDF.

4. **Architecture and Structural Engineering**
   - Specifying sloped roofs, ramps, and floor slabs using intercept or three-point forms.
   - Computing vertical or perpendicular clearances between parallel structural floors.
   - Determining intersection lines where two pitched roof planes meet.
   - **Example:** Measuring the perpendicular gap between two parallel floor slabs ax + by + cz + d₁ = 0 and ax + by + cz + d₂ = 0 gives d = |d₁ − d₂| / √(a² + b² + c²).
   - Check: Directly matches Section 6.9 of the PDF.

5. **Physics and Classical Mechanics**
   - Describing inclined planes and normal reaction force directions in statics and dynamics.
   - Calculating perpendicular projections of position vectors onto constraint planes.
   - Evaluating angles between intersecting force or mirror planes using normal vectors.
   - **Example:** The angle θ between two intersecting planes satisfies cos θ = ±(a₁a₂ + b₁b₂ + c₁c₂) / [√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²)].
   - Check: Directly matches Illustration 7 of the PDF.

6. **Optics and Ray Reflections**
   - Modeling flat mirrors and optical beam splitters as mathematical planes.
   - Locating virtual images behind plane mirrors using perpendicular reflection formulas.
   - Ensuring optical alignment by testing whether normal vectors of mirrors are orthogonal.
   - **Example:** Locating the virtual image of a point source in a flat mirror requires finding the point B whose midpoint with the source lies on the mirror plane.

7. **Geophysics and Geology**
   - Representing flat geological strata, fault planes, and bedding planes in subsurface models.
   - Determining whether borehole sample points are coplanar within a single rock layer.
   - Calculating true thickness between two parallel sedimentary rock layers.
   - **Example:** Checking whether four survey points lie on the same flat stratum uses the three-point determinant equation followed by substituting the fourth point.
   - Check: Directly matches Illustration 6 of the PDF.

8. **Aviation and Navigation**
   - Defining flat flight-level corridors and restricted airspace boundaries.
   - Measuring perpendicular separation distance between an aircraft position and a boundary plane.
   - Testing whether two flight approach paths lie on intersecting or parallel glide planes.
   - **Example:** Determining the perpendicular distance from the origin radar station to a glide plane ax + by + cz + d = 0 yields ρ = −d / √(a² + b² + c²).
   - Check: Directly matches Section 6.7 of the PDF.

**Sources:**
- Computer Graphics and 3D Rendering: PDF Section 6.1–6.2, Illustration 12 (conceptual use only)
- Computer-Aided Design (CAD) and Solid Modeling: PDF Section 6.8 (conceptual use only)
- Robotics and Collision Detection: PDF Section 6.7 (p. 65)
- Architecture and Structural Engineering: PDF Section 6.9 (p. 66)
- Physics and Classical Mechanics: PDF Illustration 7 (p. 70)
- Optics and Ray Reflections: PDF Illustration 12 (pp. 72–73)
- Geophysics and Geology: PDF Illustration 6 (pp. 69–70)
- Aviation and Navigation: PDF Section 6.7 (p. 65)
- PDF: Unit 6, Sections 6.1–6.9 & Illustrations 1–15 (pp. 64–75)

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
| :--- | :--- | :--- | :--- |
| Historical Background | René Descartes (1596–1650), *La Géométrie* (1637) — introduced coordinate equations for geometry | textbook-standard (Boyer & Merzbach; Kline) | high |
| Historical Background | Pierre de Fermat (1607–1665), *Ad locos planos et solidos isagoge* (1636, pub. 1679) — formulated linear locus equations | textbook-standard (Boyer & Merzbach; Kline) | high |
| Historical Background | Leonhard Euler (1707–1783), *Introductio in analysin infinitorum* (1748) — systematized 3D plane equations | textbook-standard (Boyer & Merzbach; Kline) | high |
| Real-World Applications (3) | ρ = ±(ax₁ + by₁ + cz₁ + d) / √(a² + b² + c²) | PDF: Section 6.7 (p. 65) | high |
| Real-World Applications (4) | d = \|d₁ − d₂\| / √(a² + b² + c²) | PDF: Section 6.9 (p. 66) | high |
| Real-World Applications (5) | cos θ = ±(a₁a₂ + b₁b₂ + c₁c₂) / [√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²)] | PDF: Illustration 7 (p. 70) | high |
| Real-World Applications (7) | Coplanarity of four points via three-point determinant | PDF: Illustration 6 (pp. 69–70) | high |
| Real-World Applications (8) | ρ = −d / √(a² + b² + c²) | PDF: Section 6.7 (p. 65) | high |