## Context

The calculator currently supports addition, subtraction, multiplication, and division. This design extends the capabilities to include power and square root operations, maintaining the existing Flask backend and Vanilla JS frontend architecture.

## Goals / Non-Goals

**Goals:**
- Implement `power` and `sqrt` API endpoints.
- Update the UI with buttons for these operations.
- Ensure proper error handling for square roots of negative numbers.
- Maintain consistency with existing API patterns.

**Non-Goals:**
- Scientific calculator features like log, sin, cos.
- Complex number support.

## Decisions

### Backend Logic: Python `math` Module
**Rationale:** The `math` module is part of the Python standard library and provides robust implementations for `pow()` and `sqrt()`.

### UI Layout: Additional Row/Buttons
**Rationale:** We will add a new row of buttons or adjust the grid to include `^` and `√`. This maintains the clean look while adding functionality.

### Error Handling: 400 Bad Request for invalid `sqrt`
**Rationale:** Calculating the square root of a negative number (without complex support) is a client-side input error, so returning HTTP 400 is appropriate.

## Risks / Trade-offs

- **[Risk]** Precision issues with large powers ➔ **[Mitigation]** Standard Python float precision is usually sufficient for a basic calculator, but we will document the limitation if needed.
- **[Trade-off]** UI might become cluttered ➔ We will use a consistent button style and grid layout to manage the additional controls.
