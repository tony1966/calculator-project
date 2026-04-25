## Context

The project is currently a skeleton Flask application. This change implements the core functionality. We are constrained to Python 3.12, Flask, and Vanilla JS/HTML/CSS as per project guidelines.

## Goals / Non-Goals

**Goals:**
- Provide a robust API for basic arithmetic.
- Implement a user-friendly web interface.
- Ensure proper error handling (e.g., division by zero).
- maintain a modular structure for future expansion.

**Non-Goals:**
- Advanced mathematical functions (trigonometry, calculus).
- Persistent calculation history (no database).
- User accounts or authentication.

## Decisions

### Backend Framework: Flask
**Rationale:** Flask is already a project dependency and is well-suited for a lightweight API.

### Frontend Strategy: Vanilla JS + HTML5 + CSS3
**Rationale:** Avoids unnecessary build tools or heavy frameworks, adhering to the project's "Vanilla JS" preference. It ensures fast load times and simple deployment.

### API Design: POST endpoints
**Rationale:** Using POST for all arithmetic operations (`/api/add`, `/api/subtract`, etc.) provides a consistent interface and allows for larger payloads in the future if we support operations on more than two numbers.

### Modular Arithmetic Logic
**Rationale:** Separating the math logic from the Flask route handlers into a dedicated `calculator/logic.py` module makes the code more testable and maintainable.

## Risks / Trade-offs

- **[Risk]** Invalid user input (non-numeric) ➔ **[Mitigation]** Strict input validation in both frontend and backend API.
- **[Risk]** Division by zero ➔ **[Mitigation]** Specific check and 400 Bad Request response in the division endpoint.
- **[Trade-off]** No persistent history ➔ We prioritize simplicity and speed for this basic version.
