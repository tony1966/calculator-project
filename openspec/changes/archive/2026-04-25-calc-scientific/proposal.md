## Why

The current calculator supports basic arithmetic, powers, and roots, but lacks advanced scientific functions required for engineering and mathematical computations. Adding trigonometric and logarithmic functions will make it a more comprehensive tool.

## What Changes

- Add scientific API endpoints for trigonometry (sin, cos, tan) and logarithms (log, ln).
- Expand the UI to include a "Scientific" mode or additional buttons for these functions.
- Ensure the frontend can handle single-operand scientific functions.

## Capabilities

### New Capabilities
- `scientific-functions`: Provides REST endpoints for trigonometric (sin, cos, tan) and logarithmic (log, ln) operations.

### Modified Capabilities
- `calculator-ui`: Update the interface to include scientific function buttons and handle their state.

## Impact

- `calculator/logic.py`: Add `sin`, `cos`, `tan`, `log`, and `ln` functions.
- `main.py`: Add new `/api/scientific/*` routes.
- `static/index.html`: Add scientific function buttons.
- `static/script.js`: Update UI logic for scientific operations.
