## ADDED Requirements

### Requirement: Power Endpoint
The system SHALL provide a REST endpoint `/api/power` that accepts a base `a` and an exponent `b` and returns `a` raised to the power of `b`.

#### Scenario: Successful exponentiation
- **WHEN** user sends a POST request to `/api/power` with JSON body `{"a": 2, "b": 3}`
- **THEN** system SHALL return `{"result": 8}` with HTTP 200

### Requirement: Square Root Endpoint
The system SHALL provide a REST endpoint `/api/sqrt` that accepts a number `a` and returns its square root.

#### Scenario: Successful square root
- **WHEN** user sends a POST request to `/api/sqrt` with JSON body `{"a": 9}`
- **THEN** system SHALL return `{"result": 3}` with HTTP 200

#### Scenario: Square root of negative number
- **WHEN** user sends a POST request to `/api/sqrt` with JSON body `{"a": -1}`
- **THEN** system SHALL return an error message `{"error": "Cannot calculate square root of a negative number"}` with HTTP 400
