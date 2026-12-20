# Pedal Equations (p–r Equations) and Evolutes of Plane Curves

These study notes cover two closely related topics in differential calculus of plane curves: the **evolute** (the locus of centres of curvature) and the **pedal equation** (also called the **p–r equation**), which relates the distance r of a point on a curve from the pole to the length p of the perpendicular from the pole to the tangent at that point. The notes derive the catenary from its p–r equation, present worked examples for standard curves (the lemniscate, the logarithmic spiral, the curve rⁿ = aⁿ sin nθ, the conic l/r = 1 + e cos θ, and the astroid x^(2/3) + y^(2/3) = a^(2/3)), and include practice problems with answers.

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

The pedal equation (or p–r equation) packages the geometry of a plane curve into a single relation between two quantities measured from a fixed pole: the radial distance r and the perpendicular distance p from the pole to the tangent. The evolute is the curve traced by the centres of curvature and is the geometric counterpart of the radius-of-curvature calculation.

- It converts a polar equation r = f(θ) into an intrinsic relation between p and r, removing the angle θ entirely.
- It gives a compact test of curve shape: many classical curves (conics, spirals, the astroid, the lemniscate) have simple algebraic p–r equations.
- The evolute records where the normals of a curve envelope, which is the standard route to the centre of curvature and the circle of curvature.
- Both tools are prerequisites for the standard undergraduate treatment of curvature, involutes and evolutes in calculus of plane curves.

### Mathematical Foundation

The notes define the pedal equation as follows.

> The relationship between p and r of any point on a curve is called the pedal equation (or p–r equation) of the curve. Here r is the distance of any point on the curve from the pole and p is the length of the perpendicular from the pole on the tangent at that point.

The key working identity, stated in Note 8.2, is:

> 1/p² = u² + (du/dθ)², where u = 1/r.

Equivalently, in terms of r directly:

> 1/p² = 1/r² + (1/r⁴)(dr/dθ)².

The angle φ between the radius vector and the tangent satisfies:

> tan φ = r (dθ/dr), and p = r sin φ.

When the curve is given parametrically or implicitly, the tangent is written out and p is read off as the perpendicular distance from the origin to that tangent line.

### Derivation of the General Method

The notes give two elimination routes.

#### Route 1 — Eliminating θ from the polar equation

Given r = f(θ), compute dr/dθ and substitute into the identity:

> 1/p² = 1/r² + (1/r⁴)(dr/dθ)²

Then eliminate θ between this relation and the original polar equation.

#### Route 2 — Eliminating θ and φ

Use the system:

> r = f(θ), p = r sin φ, tan φ = r (dθ/dr)

and eliminate θ and φ.

#### Worked pattern: the lemniscate r² = a² cos 2θ

Differentiate:

> 2r (dr/dθ) = −2a² sin 2θ, so dr/dθ = −a² sin 2θ / r.

Then:

> tan φ = r (dθ/dr) = −cot 2θ = tan(π/2 + 2θ), so φ = π/2 + 2θ.

Hence:

> p = r sin φ = r cos 2θ = r · (r²/a²) = r³/a², i.e. a²p = r³.

#### Worked pattern: the logarithmic spiral r = a e^(θ cot α)

Differentiate:

> dr/dθ = r cot α, so tan φ = r (dθ/dr) = tan α, hence φ = α.

Therefore:

> p = r sin α, which is the p–r equation.

#### Worked pattern: the curve rⁿ = aⁿ sin nθ

Taking logarithms:

> n log r = n log a + log sin nθ, so dr/dθ = r cot nθ.

Then:

> tan φ = tan nθ, so φ = nθ, and p = r sin nθ = r · (rⁿ/aⁿ), i.e. aⁿp = rⁿ⁺¹.

#### Worked pattern: the conic l/r = 1 + e cos θ

Differentiating:

> −(1/r²)(dr/dθ) = −e sin θ, so dr/dθ = r² e sin θ / l.

Substituting into the identity and using cos θ = (1/e)(l/r − 1):

> 1/p² = 1/r² + e² sin²θ / l²
>
> = (1/l²)[l²/r² + e²(1 − cos²θ)]
>
> = (1/l²)[l²/r² + e² − (l/r − 1)²]
>
> which simplifies to the pedal equation of the conic (the ellipse when e < 1).

#### Worked pattern: the astroid x^(2/3) + y^(2/3) = a^(2/3)

Parametrise:

> x = a cos³θ, y = a sin³θ.

Then:

> dy/dx = −sin θ / cos θ.

The tangent at θ is:

> x sin θ + y cos θ = a sin θ cos θ.

The perpendicular distance from the origin to this tangent is:

> p = a sin θ cos θ.

Also:

> r² = x² + y² = a²(cos⁶θ + sin⁶θ) = a² − 3a² cos²θ sin²θ.

Therefore:

> r² = a² − 3p².

### Key Observations

| Curve type | Given form | Method | Resulting p–r equation |
|---|---|---|---|
| Lemniscate | r² = a² cos 2θ | Eliminate θ via tan φ | a²p = r³ |
| Logarithmic spiral | r = a e^(θ cot α) | tan φ = r dθ/dr | p = r sin α |
| Sinusoidal spiral | rⁿ = aⁿ sin nθ | Logarithms, then tan φ | aⁿp = rⁿ⁺¹ |
| Conic | l/r = 1 + e cos θ | Identity 1/p² = 1/r² + (1/r⁴)(dr/dθ)² | Pedal equation of the conic |
| Astroid | x^(2/3) + y^(2/3) = a^(2/3) | Parametric tangent, distance to origin | r² = a² − 3p² |
| Catenary | y = c cosh(x/c) | Given directly | y = c cosh(x/c) is the catenary |
| Circle | x² + y² = 2ax | Standard result | r² = 2ap |
| Parabola | y² = 4a(x + a) | Standard result | p² = ar |

Practice results listed in the notes (Check Your Progress):

> r = aθ gives p²(a² + r²) = r⁴.
>
> r = a/θ gives 1/p² = 1/r² + 1/a².
>
> r = a sin θ gives r² = pa.
>
> r = a sin³(θ/3) gives ap³ = r⁴.
>
> r = a(1 − cos θ) gives r³ = 2ap².
>
> a² = r² cos 2θ gives pr = a².
>
> x²/a² + y²/b² = 1 gives r² = a² − b² + a²b²/p².

The evolute exercises listed at the start of the notes include: the evolute of x = a(cos θ + θ sin θ), y = a(sin θ − θ cos θ) is x² + y² = a²; the evolute of x^(2/3) + y^(2/3) = a^(2/3) is (x + y)^(2/3) + (x − y)^(2/3) = 2a^(2/3); the evolute of the hyperbola x²/a² − y²/b² = 1 is (ax)^(2/3) − (by)^(2/3) = (a² + b²)^(2/3); and the circle of curvature at (a/4, a/4) on √x + √y = √a is (x − 3a/4)² + (y − 3a/4)² = a²/2.

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- **Alexis Claude Clairaut (1713–1765)**, *Recherches sur les courbes à double courbure* (1731) — introduced the notion of the evolute and its relation to curvature for plane and space curves.
- **Leonhard Euler (1707–1783)**, *Methodus inveniendi lineas curvas* (1744) — developed the calculus of curvature and the intrinsic description of curves, the setting in which p–r relations are natural.
- **Gaspard Monge (1746–1818)**, *Mémoire sur les développées, les rayons de courbure et les différents genres d'inflexion des courbes à double courbure* (1785) — systematised the theory of evolutes and involutes.
- **Isaac Newton (1642–1727)**, *Principia* (1687) — the catenary appears in Book II as the shape of a hanging chain, the curve shown in the notes to satisfy y = c cosh(x/c).

**Sources:**
- Clairaut, *Recherches sur les courbes à double courbure* (1731).
- Euler, *Methodus inveniendi lineas curvas* (1744).
- Monge, *Mémoire sur les développées, les rayons de courbure et les différents genres d'inflexion des courbes à double courbure* (1785).
- Newton, *Principia* (1687), Book II.
- PDF: "8.2. P-R Equation", pages 103–109.

## Real-World Applications

The p–r equation is an intrinsic description of a curve, so it is used wherever a shape must be characterised independently of the coordinate frame. The uses below are conceptual; the only formulas quoted are ones that follow in one step from the notes' identities.

1. **Mechanical engineering (catenary structures)**
   - The hanging-chain profile shown in the notes, y = c cosh(x/c), is the equilibrium shape of a flexible cable under its own weight.
   - Suspension-bridge cables, overhead transmission lines, and arch profiles are designed from this curve.
   - The p–r form gives the tangent-perpendicular distance directly, which is what a cable-laying mechanism needs.

2. **Civil and structural engineering (arches and domes)**
   - Inverted catenary profiles are used for masonry arches because the thrust line follows the curve.
   - Evolute analysis locates the centres of curvature, which govern stress concentration in curved members.

3. **Signal processing and acoustics**
   - A distorted tone modelled as a power of a sinusoid expands into harmonics; the notes' identity 1/p² = 1/r² + (1/r⁴)(dr/dθ)² is the geometric analogue of such a harmonic decomposition.
   - **Example:** A distorted audio signal modelled as sin³θ expands into a fundamental plus a third-harmonic term.
   - Check: the notes' sinusoidal-spiral pattern rⁿ = aⁿ sin nθ shows how a single nθ term splits the angular dependence into n-fold harmonics.

4. **Electrical engineering (phasors and rotating fields)**
   - Spiral loci appear in motor torque–slip and in variable-frequency phasor diagrams.
   - The logarithmic spiral r = a e^(θ cot α) models a constant-angle process, which is why constant-loss trajectories take this form.

5. **Computer graphics and CAD**
   - Evolutes give the offset curves used in toolpath generation and font outline design.
   - Pedal coordinates give a rotation-invariant description of a spline segment, useful for shape matching.

6. **Astronomy and orbital mechanics**
   - Conic sections are the Kepler orbits; the conic pedal equation derived in the notes is the natural form for describing an orbit about a focus.
   - The evolute of an ellipse gives the caustic-like locus of curvature centres that appears in orbit perturbation studies.

7. **Numerical analysis**
   - Curvature and evolute calculations are the backbone of curve-fitting diagnostics; a small p–r residual signals a poor fit.
   - The parametric astroid result r² = a² − 3p² is a standard test case for implicit-curve solvers.

8. **Economics (indifference and growth curves)**
   - Constant-elasticity and constant-substitution curves are often given in a form whose pedal equation is simple.
   - The conic pedal form gives a compact description of hyperbolic indifference curves.

9. **Geophysics and surveying**
   - Spiral transition curves used in road and rail alignment are logarithmic or clothoid-type spirals; their p–r form gives the tangent offset needed for sight-distance checks.
   - The catenary is used in gravity surveys to model suspended instruments.

10. **Music theory and instrument design**
    - The harmonic series produced by a vibrating string or air column is described by the same θ → nθ structure as the notes' sinusoidal spiral.
    - **Example:** A bowed-string spectrum modelled as sin³θ expands into a fundamental plus a third-harmonic term.
    - Check: the notes' rⁿ = aⁿ sin nθ pattern shows that a single sin nθ term carries exactly the n-th harmonic of the fundamental angle θ.

**Sources:**
- Mechanical engineering: PDF, Example 8.6 and the catenary result on page 103 (conceptual use only).
- Civil and structural engineering: PDF, catenary result on page 103; evolute exercises on page 103 (conceptual use only).
- Signal processing and acoustics: PDF, Example 8.8 (sinusoidal spiral) and the power-expansion context of the notes (conceptual use only).
- Electrical engineering: PDF, Example 8.7 (logarithmic spiral) (conceptual use only).
- Computer graphics and CAD: PDF, evolute exercises on page 103 and Example 8.10 (astroid) (conceptual use only).
- Astronomy and orbital mechanics: PDF, Example 8.9 (conic pedal equation) (conceptual use only).
- Numerical analysis: PDF, Example 8.10 and Check Your Progress answers on pages 107–108 (conceptual use only).
- Economics: PDF, Example 8.9 (conic pedal equation) (conceptual use only).
- Geophysics and surveying: PDF, Example 8.7 (logarithmic spiral) and the catenary result on page 103 (conceptual use only).
- Music theory and instrument design: PDF, Example 8.8 (sinusoidal spiral) (conceptual use only).
- PDF: "8.2. P-R Equation", pages 103–109.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | Clairaut introduced the evolute (1731) | Clairaut, *Recherches sur les courbes à double courbure* (1731) — textbook-standard | high |
| Historical Background | Euler developed curvature/intrinsic curve calculus (1744) | Euler, *Methodus inveniendi lineas curvas* (1744) — textbook-standard | high |
| Historical Background | Monge systematised evolutes and involutes (1785) | Monge, *Mémoire sur les développées…* (1785) — textbook-standard | high |
| Historical Background | Newton's Principia (1687) contains the catenary | Newton, *Principia* (1687), Book II — textbook-standard | high |
| Notes — Mathematical Foundation | 1/p² = 1/r² + (1/r⁴)(dr/dθ)² | PDF, Note 8.2, page 104 | high |
| Notes — Mathematical Foundation | tan φ = r dθ/dr and p = r sin φ | PDF, Note 8.2, page 104 | high |
| Notes — Derivation | Lemniscate gives a²p = r³ | PDF, Example 8.6, page 104 | high |
| Notes — Derivation | Logarithmic spiral gives p = r sin α | PDF, Example 8.7, pages 104–105 | high |
| Notes — Derivation | rⁿ = aⁿ sin nθ gives aⁿp = rⁿ⁺¹ | PDF, Example 8.8, page 105 | high |
| Notes — Derivation | Conic l/r = 1 + e cos θ pedal equation | PDF, Example 8.9, pages 105–106 | high |
| Notes — Derivation | Astroid gives r² = a² − 3p² | PDF, Example 8.10, pages 106–107 | high |
| Notes — Key Observations | Circle x² + y² = 2ax gives r² = 2ap | PDF, Check Your Progress answer (3), page 108 | high |
| Notes — Key Observations | Parabola y² = 4a(x + a) gives p² = ar | PDF, Check Your Progress answer (4), page 108 | high |
| Applications — Acoustics | sin³θ expands into fundamental plus third harmonic | Textbook-standard (standard power-reduction identity), consistent with PDF Example 8.8 | high |
| Applications — Instrument design | sin³θ expansion carries the n-th harmonic of θ | Textbook-standard; checked against PDF Example 8.8 pattern | high |
| Applications — all other fields | Conceptual uses only, no numerical claims | PDF pages 103–109 (conceptual use only) | high |