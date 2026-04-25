## ADDED Requirements

### Requirement: Addition Endpoint
The system SHALL provide a REST endpoint `/api/add` that accepts two numbers and returns their sum.

#### Scenario: Successful addition
- **WHEN** user sends a POST request to `/api/add` with JSON body `{"a": 5, "b": 3}`
- **THEN** system SHALL return `{"result": 8}` with HTTP 200

### Requirement: Subtraction Endpoint
The system SHALL provide a REST endpoint `/api/subtract` that accepts two numbers and returns their difference.

#### Scenario: Successful subtraction
- **WHEN** user sends a POST request to `/api/subtract` with JSON body `{"a": 10, "b": 4}`
- **THEN** system SHALL return `{"result": 6}` with HTTP 200

### Requirement: Multiplication Endpoint
The system SHALL provide a REST endpoint `/api/multiply` that accepts two numbers and returns their product.

#### Scenario: Successful multiplication
- **WHEN** user sends a POST request to `/api/multiply` with JSON body `{"a": 6, "b": 7}`
- **THEN** system SHALL return `{"result": 42}` with HTTP 200

### Requirement: Division Endpoint
The system SHALL provide a REST endpoint `/api/divide` that accepts two numbers and returns their quotient.

#### Scenario: Successful division
- **WHEN** user sends a POST request to `/api/divide` with JSON body `{"a": 12, "b": 3}`
- **THEN** system SHALL return `{"result": 4}` with HTTP 200

#### Scenario: Division by zero
- **WHEN** user sends a POST request to `/api/divide` with JSON body `{"a": 12, "b": 0}`
- **THEN** system SHALL return an error message `{"error": "Division by zero"}` with HTTP 400
