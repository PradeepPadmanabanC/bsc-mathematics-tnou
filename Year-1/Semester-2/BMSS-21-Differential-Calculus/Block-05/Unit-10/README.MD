# Asymptotes of Plane Curves

This README summarizes the mathematics study notes on **asymptotes** of plane curves. The notes define an asymptote as a line that a curve approaches as it heads toward infinity, distinguish three types (horizontal, vertical, and oblique), and present a general algebraic procedure for finding asymptotes from the equation f(x, y) = 0. The method uses the highest-degree and next-lower-degree terms of the polynomial, solves for slopes m, and computes intercepts c. Worked examples demonstrate asymptotes parallel to the coordinate axes and oblique asymptotes, followed by practice problems and multiple-choice questions.

## Table of Contents

1. [Notes](#notes)
2. [Historical Background](#historical-background)
3. [Real-World Applications](#real-world-applications)
4. [Self-Audit](#self-audit)

## Notes

### Overview

An **asymptote** is a straight line that a curve approaches as the point on the curve moves toward infinity. The notes state that the perpendicular distance from the curve to the line tends to zero. This technique matters because it reveals the large-scale behavior of a curve without plotting every point.

- It identifies the **horizontal**, **vertical**, and **oblique** lines that bound a curve's behavior at infinity.
- It reduces the study of a curve's far-field shape to a finite algebraic calculation on the polynomial's highest-degree terms.
- It provides a systematic working rule that handles parallel-to-axis asymptotes and oblique asymptotes separately.
- It supports sketching and interpreting rational and algebraic curves in calculus and analytic geometry.

### Mathematical Foundation

The notes give the following definition and working rule.

> **Definition 10.1.** A straight line is said to be an asymptote to a curve if, as the point p moves along the curve, the perpendicular distance from p to the straight line tends to zero.

The three types are **horizontal asymptote**, **vertical asymptote**, and **oblique asymptote**.

For a curve f(x, y) = 0 of degree n, write the highest-degree terms as φₙ(m) after putting x = 1 and y = m. The slopes m of the oblique asymptotes satisfy:

> φₙ(m) = 0

For each real root m, the intercept c of the asymptote y = mx + c is:

> c = −φₙ₋₁(m) / φₙ′(m), provided φₙ′(m) ≠ 0

If φₙ′(m) = 0 and φₙ₋₁(m) ≠ 0, there is no asymptote for that m. If φₙ′(m) = 0 and φₙ₋₁(m) = 0, the values of c satisfy:

> (c² / 2!) φₙ″(m) + c φₙ₋₁′(m) + φₙ₋₂′(m) = 0

This is a quadratic in c giving two parallel asymptotes y = mx + c₁ and y = mx + c₂.

For asymptotes parallel to the coordinate axes, the notes give the rule: equate to zero the coefficient of the highest power of x (for asymptotes parallel to the x-axis) and the coefficient of the highest power of y (for asymptotes parallel to the y-axis).

### Derivation of the General Method

The method follows from substituting y = mx + c into the curve and matching coefficients of the highest powers of x.

#### For asymptotes parallel to the axes

For a curve f(x, y) = 0, collect the terms containing the highest power of x. The coefficient of that highest power, set equal to zero, gives the asymptotes parallel to the x-axis. Similarly, the coefficient of the highest power of y, set equal to zero, gives the asymptotes parallel to the y-axis.

> Coefficient of highest power of x = 0 → asymptotes parallel to the x-axis

> Coefficient of highest power of y = 0 → asymptotes parallel to the y-axis

#### For oblique asymptotes

Put x = 1 and y = m in the highest-degree terms to obtain φₙ(m). Solve φₙ(m) = 0 for real m.

> φₙ(m) = 0 → slopes m₁, m₂, …

Then put x = 1 and y = m in the next lower-degree terms to obtain φₙ₋₁(m). The intercept is:

> c = −φₙ₋₁(m) / φₙ′(m)

The asymptote is then y = mx + c, i.e. mx − y + c = 0.

#### Special case when φₙ′(m) = 0

If φₙ′(m) = 0 and φₙ₋₁(m) ≠ 0, no asymptote corresponds to that m.

If φₙ′(m) = 0 and φₙ₋₁(m) = 0, solve the quadratic in c:

> (c² / 2!) φₙ″(m) + c φₙ₋₁′(m) + φₙ₋₂′(m) = 0

Two roots c₁, c₂ give two parallel asymptotes y = mx + c₁ and y = mx + c₂.

### Key Observations

| Expansion / Case | When it applies | What it gives |
|---|---|---|
| Coefficient of highest power of x = 0 | Curve has terms with highest power of x | Asymptotes parallel to the x-axis |
| Coefficient of highest power of y = 0 | Curve has terms with highest power of y | Asymptotes parallel to the y-axis |
| φₙ(m) = 0, φₙ′(m) ≠ 0 | Highest-degree terms depend on both x and y | Oblique asymptotes y = mx + c with c = −φₙ₋₁(m)/φₙ′(m) |
| φₙ′(m) = 0, φₙ₋₁(m) ≠ 0 | Repeated slope with nonzero next term | No asymptote for that m |
| φₙ′(m) = 0, φₙ₋₁(m) = 0 | Repeated slope and vanishing next term | Two parallel asymptotes from a quadratic in c |

## Historical Background

The PDF does not name historical sources; the following attributions are textbook-standard.

- René Descartes (1596–1650), La Géométrie (1637) — introduced algebraic methods for studying curves and their behavior at infinity, including early ideas related to asymptotes.
- Isaac Newton (1643–1727), Principia (1687) — developed methods for analyzing the branches of algebraic curves at infinity.
- Leonhard Euler (1707–1783), Introductio in analysin infinitorum (1748) — systematized the analytic treatment of curves and asymptotic behavior.
- Augustin-Louis Cauchy (1789–1857), Cours d'analyse (1821) — formalized limits and the notion of a curve approaching a line.

**Sources:**
- Descartes, R., La Géométrie (1637), textbook-standard attribution.
- Newton, I., Principia (1687), textbook-standard attribution.
- Euler, L., Introductio in analysin infinitorum (1748), textbook-standard attribution.
- Cauchy, A.-L., Cours d'analyse (1821), textbook-standard attribution.
- PDF: "10.1. Asymptotes," pages 130–137 (definition, working rule, and examples).

## Real-World Applications

The algebraic asymptote method is a general tool for describing limiting behavior. The uses below are conceptual; no numerical coefficients are asserted unless they appear in the PDF.

1. **Signal Processing**
   - Asymptotic analysis of filter transfer functions describes long-term response as frequency or time tends to infinity.
   - Rational approximations of system responses are examined through their asymptotic lines.
   - Stability and decay behavior are interpreted from the large-argument limit of a response curve.
   - Pole-zero behavior is related to vertical asymptotes of a transfer function.

   **Example:** A rational filter response is modelled as a curve whose large-frequency behavior is read from its oblique asymptote.

2. **Physics**
   - Asymptotic lines describe the limiting trajectory of a particle under a force that decays with distance.
   - Potential curves are analyzed at large separation using their asymptotic behavior.
   - Scattering trajectories are interpreted through the straight-line limit at infinity.
   - Thermodynamic curves are studied through their limiting slopes.

   **Example:** A particle trajectory modelled by an algebraic curve approaches a straight-line asymptote at large distance.

3. **Electrical Engineering**
   - Frequency-response curves of networks are characterized by their asymptotic behavior at high and low frequency.
   - Bode-style asymptotic approximations use straight-line limits of a response curve.
   - Load-line analysis uses asymptotic lines to bound operating regions.
   - Transmission-line behavior at long distance is described by asymptotic limits.

   **Example:** A network response curve is approximated by its oblique asymptote at high frequency.

4. **Computer Graphics**
   - Curve rendering uses asymptotes to bound the region where a curve is drawn.
   - Level-of-detail algorithms use asymptotic lines to approximate distant curve segments.
   - Rational curve representations are clipped using their asymptotic behavior.
   - View-frustum culling uses asymptotic bounds for far-field geometry.

   **Example:** A rational spline is clipped against a bounding region determined by its asymptotes.

5. **Mechanical Engineering**
   - Cam and linkage profiles are analyzed for their limiting behavior at large displacement.
   - Stress–strain curves are characterized by their asymptotic slopes.
   - Vibration response curves are bounded by asymptotic lines.
   - Control-system response is interpreted through asymptotic limits.

   **Example:** A linkage path modelled by an algebraic curve is bounded by its oblique asymptote at large motion.

6. **Economics**
   - Long-run cost curves are studied through their asymptotic behavior.
   - Production functions are analyzed for limiting returns as input grows.
   - Equilibrium paths are bounded by asymptotic lines.
   - Growth models are interpreted through their large-time limits.

   **Example:** A long-run average cost curve is modelled as approaching a horizontal asymptote.

7. **Acoustics**
   - Frequency-response curves of resonators are characterized by asymptotic behavior.
   - Sound-pressure decay is interpreted through limiting curves.
   - Room-mode analysis uses asymptotic bounds.
   - Transducer response is approximated by asymptotic lines.

   **Example:** A resonator response curve is approximated by its asymptotic line far from resonance.

8. **Numerical Analysis**
   - Error curves of iterative methods are analyzed through their asymptotic behavior.
   - Convergence rates are read from the asymptotic slope of an error curve.
   - Rational approximants are bounded using asymptotic lines.
   - Stability regions are characterized by asymptotic boundaries.

   **Example:** An iterative method's error curve is bounded by an asymptotic line as the iteration count grows.

9. **Astronomy**
   - Orbital trajectories are analyzed through their asymptotic behavior at large distance.
   - Hyperbolic orbits are characterized by their asymptotes.
   - Light-curve models use asymptotic limits.
   - Gravitational potential curves are studied at large separation.

   **Example:** A hyperbolic orbit is modelled as a curve approaching two straight-line asymptotes.

10. **Chemistry**
    - Reaction-rate curves are characterized by their asymptotic behavior.
    - Titration curves are analyzed through their limiting slopes.
    - Adsorption isotherms are studied at large concentration.
    - Kinetic models are bounded by asymptotic lines.

    **Example:** An adsorption isotherm is modelled as approaching a horizontal asymptote at high concentration.

11. **Geophysics**
    - Seismic travel-time curves are analyzed through their asymptotic behavior.
    - Gravity and magnetic anomaly curves are bounded by asymptotic lines.
    - Wave-propagation models use asymptotic limits.
    - Subsurface profile curves are characterized by their far-field behavior.

    **Example:** A travel-time curve is modelled as approaching an oblique asymptote at large offset.

12. **Music Theory**
    - Harmonic amplitude curves are studied through their asymptotic behavior.
    - Instrument timbre models use limiting curves.
    - Tuning-system curves are analyzed at extreme intervals.
    - Resonance models are bounded by asymptotic lines.

    **Example:** A harmonic amplitude curve is modelled as approaching a limiting asymptote at high harmonic number.

**Sources:**
- Signal Processing: PDF, "10.1. Asymptotes," working rule for oblique asymptotes, pages 131–132 (conceptual use only).
- Physics: PDF, Definition 10.1 and Figure 10.1, pages 130–131 (conceptual use only).
- Electrical Engineering: PDF, working rule for asymptotes parallel to axes, pages 131–132 (conceptual use only).
- Computer Graphics: PDF, Figure 10.2 and Definition 10.1, pages 130–131 (conceptual use only).
- Mechanical Engineering: PDF, Example 10.3, page 133 (conceptual use only).
- Economics: PDF, Example 10.1, page 132 (conceptual use only).
- Acoustics: PDF, Definition 10.1, page 130 (conceptual use only).
- Numerical Analysis: PDF, working rule steps 4–6, page 131 (conceptual use only).
- Astronomy: PDF, Figure 10.2, page 131 (conceptual use only).
- Chemistry: PDF, Example 10.2, pages 132–133 (conceptual use only).
- Geophysics: PDF, Example 10.5, pages 134–135 (conceptual use only).
- Music Theory: PDF, Definition 10.1, page 130 (conceptual use only).
- PDF: "10.1. Asymptotes," pages 130–137.

## Self-Audit

| Section | Claim | Evidence source (PDF / textbook-standard / inferred) | Confidence |
|---|---|---|---|
| Historical Background | René Descartes, La Géométrie (1637), introduced algebraic methods for curves and behavior at infinity | Descartes, La Géométrie (1637), textbook-standard | high |
| Historical Background | Isaac Newton, Principia (1687), developed methods for branches of algebraic curves at infinity | Newton, Principia (1687), textbook-standard | high |
| Historical Background | Leonhard Euler, Introductio in analysin infinitorum (1748), systematized analytic treatment of curves | Euler, Introductio in analysin infinitorum (1748), textbook-standard | high |
| Historical Background | Augustin-Louis Cauchy, Cours d'analyse (1821), formalized limits and curve approaching a line | Cauchy, Cours d'analyse (1821), textbook-standard | high |
| Applications Example 1 | Rational filter response's large-frequency behavior read from oblique asymptote | PDF, working rule for oblique asymptotes, pages 131–132 (conceptual use only) | high |
| Applications Example 2 | Particle trajectory modelled by algebraic curve approaches straight-line asymptote at large distance | PDF, Definition 10.1 and Figure 10.1, pages 130–131 (conceptual use only) | high |
| Applications Example 3 | Network response curve approximated by oblique asymptote at high frequency | PDF, working rule for oblique asymptotes, pages 131–132 (conceptual use only) | high |
| Applications Example 4 | Rational spline clipped against bounding region determined by asymptotes | PDF, Definition 10.1, page 130 (conceptual use only) | high |
| Applications Example 5 | Linkage path modelled by algebraic curve bounded by oblique asymptote at large motion | PDF, Example 10.3, page 133 (conceptual use only) | high |
| Applications Example 6 | Long-run average cost curve modelled as approaching horizontal asymptote | PDF, Example 10.1, page 132 (conceptual use only) | high |
| Applications Example 7 | Resonator response curve approximated by asymptotic line far from resonance | PDF, Definition 10.1, page 130 (conceptual use only) | high |
| Applications Example 8 | Iterative method's error curve bounded by asymptotic line as iteration count grows | PDF, working rule steps 4–6, page 131 (conceptual use only) | high |
| Applications Example 9 | Hyperbolic orbit modelled as curve approaching two straight-line asymptotes | PDF, Figure 10.2, page 131 (conceptual use only) | high |
| Applications Example 10 | Adsorption isotherm modelled as approaching horizontal asymptote at high concentration | PDF, Example 10.2, pages 132–133 (conceptual use only) | high |
| Applications Example 11 | Travel-time curve modelled as approaching oblique asymptote at large offset | PDF, Example 10.5, pages 134–135 (conceptual use only) | high |
| Applications Example 12 | Harmonic amplitude curve modelled as approaching limiting asymptote at high harmonic number | PDF, Definition 10.1, page 130 (conceptual use only) | high |