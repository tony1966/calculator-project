## Context

The calculator is extending to scientific functions. A key constraint added is that user input for trigonometric functions is in Degrees.

## Goals / Non-Goals

**Goals:**
- Implement scientific endpoints with Degree-to-Radian conversion.
- Handle `tan(90°)` and `log(x <= 0)` errors gracefully.
- Modernize the UI to accommodate 5 new buttons.

## Decisions

### Trig Conversion: math.radians()
**Rationale:** We will use `math.radians()` to convert the user's degree input before calling `math.sin()`, etc. This ensures mathematical correctness as Python's math functions expect radians.

### Tangent Guard
**Rationale:** Since `tan(90°)` results in a vertical asymptote, the backend will check if `(angle % 180) == 90` (approximately) and return a 400 error to prevent overflow or NaN issues.

### UI Integration: Responsive Button Grid
**Rationale:** Instead of a separate mode, we will integrate scientific buttons into the main grid using a secondary color to distinguish them.

## Risks / Trade-offs

- **[Risk]** Floating point precision (e.g., `tan(90)` might not be exactly 90 due to float representation) ➔ **[Mitigation]** Use a small epsilon check `abs(angle % 180 - 90) < 1e-9`.
