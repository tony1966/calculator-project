## Why

The current calculator only supports basic arithmetic (addition, subtraction, multiplication, and division). Users need to perform more complex calculations like powers (exponentiation) and square roots.

## What Changes

- Add new API endpoints for power (`x^y`) and square root (`√x`) operations.
- Update the web user interface to include buttons for these new operations.
- Integrate the frontend with the new API endpoints.

## Capabilities

### New Capabilities
- `advanced-arithmetic`: Provides REST endpoints for power and square root operations.

### Modified Capabilities
- `calculator-ui`: Add power and square root buttons to the display and handle their interactions.

## Impact

- `calculator/logic.py`: Add `power` and `sqrt` functions.
- `main.py`: Add `/api/power` and `/api/sqrt` routes.
- `static/index.html`: Add buttons for power and square root.
- `static/script.js`: Update UI logic to handle new operations.
