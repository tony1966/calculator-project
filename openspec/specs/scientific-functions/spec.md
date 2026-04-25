## ADDED Requirements

### Requirement: Trigonometric Endpoints (Degrees)
The system SHALL provide REST endpoints for sine (`/api/scientific/sin`), cosine (`/api/scientific/cos`), and tangent (`/api/scientific/tan`). 
- The input value `a` SHALL be treated as **Degrees**.
- The backend MUST convert degrees to radians before calculation.

#### Scenario: Calculate sine of 90 degrees
- **WHEN** user sends a POST request to `/api/scientific/sin` with JSON body `{"a": 90}`
- **THEN** system SHALL return `{"result": 1}` with HTTP 200

#### Scenario: Calculate invalid tangent (90 degrees)
- **WHEN** user sends a POST request to `/api/scientific/tan` with JSON body `{"a": 90}`
- **THEN** system SHALL return `{"error": "Tangent is undefined for this angle"}` with HTTP 400

### Requirement: Logarithmic Endpoints
The system SHALL provide REST endpoints for common logarithm (`/api/scientific/log`, base 10) and natural logarithm (`/api/scientific/ln`).

#### Scenario: Calculate common log
- **WHEN** user sends a POST request to `/api/scientific/log` with JSON body `{"a": 100}`
- **THEN** system SHALL return `{"result": 2}` with HTTP 200

#### Scenario: Logarithm of non-positive number
- **WHEN** user sends a POST request to `/api/scientific/ln` with JSON body `{"a": 0}`
- **THEN** system SHALL return an error message `{"error": "Logarithm of non-positive number"}` with HTTP 400
