# API Authorization Security Lab

## Project Overview

This project demonstrates practical API security testing and remediation, focusing on Broken Object-Level Authorization (BOLA), classified as API1:2023 in the OWASP API Security Top 10.

The application simulates a financial transaction system where customers should only be permitted to access transactions belonging to them.

The objective is to investigate authorization weaknesses, implement transaction ownership validation and verify security controls through manual and automated testing.

## Project Objectives

- Understand object-level authorization vulnerabilities.
- Identify unauthorized customer data exposure.
- Implement transaction ownership validation.
- Prevent cross-customer transaction access.
- Perform manual API security testing using Swagger UI.
- Develop reproducible automated security tests.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pytest
- Pytest-asyncio
- HTTPX
- Swagger UI
- Git and GitHub
- GitHub Codespaces

## Security Finding

During initial manual testing, the API returned multiple customers' transaction records instead of returning only the requested transaction.

This behaviour exposed transaction information belonging to another customer.

In a real financial application, similar weaknesses could result in:

- Unauthorized access to financial records.
- Exposure of confidential customer information.
- Customer privacy violations.
- Regulatory and reputational risks.

## Security Remediation

The application implements transaction ownership validation before returning transaction information.

The authorization logic:

1. Retrieves the requested transaction.
2. Checks whether the transaction exists.
3. Compares the transaction owner's customer ID with the supplied customer ID.
4. Rejects requests involving another customer's transaction.
5. Returns only the requested transaction when ownership matches.

Unauthorized and nonexistent transaction requests return HTTP 404 with a generic error message to avoid directly revealing whether a transaction exists.

## API Endpoint

GET /transactions/{transaction_id}

Request header:

X-Customer-ID

The current implementation uses a simulated customer identity for educational purposes.

## Security Testing Results

### Manual Testing

Manual security testing was conducted using Swagger UI.

| Test Scenario | Expected | Actual | Result |
|---|---|---|---|
| Authorized transaction access | 200 | 200 | PASS |
| Unauthorized transaction access | 404 | 404 | PASS |
| Nonexistent transaction access | 404 | 404 | PASS |

### Automated Testing

Automated asynchronous security tests were implemented using
Pytest, HTTPX and FastAPI.

**Authentication tests (test_authentication.py):**
- test_successful_login
- test_incorrect_password
- test_nonexistent_user
- test_missing_password

**Authorization tests (test_authorization.py):**
- test_authorized_access
- test_unauthorized_access
- test_nonexistent_transaction
- test_missing_token
- test_invalid_token
- test_expired_token
- test_tampered_token

**Test execution results:**

- Total automated tests: 11
- Passed: 11
- Failed: 0

All 11 automated tests passed on the main branch.

### Security Controls

- JWT-based authentication.
- Environment-based JWT secret management.
- Transaction ownership validation.
- Rejection of missing, invalid, expired and tampered tokens.
- Login validation for incorrect credentials and nonexistent users.

### Security References

- OWASP API1:2023 — Broken Object Level Authorization.
- OWASP API2:2023 — Broken Authentication.

## Project Structure

    api-authorization-security-lab/
    ├── app/
    │   ├── __init__.py
    │   └── main.py
    ├── tests/
    │   └── test_authorization.py
    ├── requirements.txt
    ├── README.md
    ├── .gitignore
    └── LICENSE

## Installation and Setup

Install the required dependencies:

    python -m pip install -r requirements.txt

Start the FastAPI application:

    python -m uvicorn app.main:app --reload

Access Swagger UI:

    http://127.0.0.1:8000/docs

Run automated security tests:

    python -m pytest -v

## Security Framework

This project focuses on:

- OWASP API1:2023 - Broken Object Level Authorization (BOLA)
- Access control
- Transaction ownership validation
- Security regression testing
- Customer data isolation

## Current Limitations

This application is an educational security lab and is not intended for production deployment.

Customer identity is currently supplied through an unverified HTTP header, which can be manipulated by the caller.

The application therefore demonstrates object-level authorization logic but does not yet provide secure authentication or reliable protection against identity impersonation.

## Future Improvements

- Implement JWT-based authentication.
- Validate customer identity using verified token claims.
- Expand authentication and authorization test coverage.
- Introduce database-backed transaction storage.
- Implement API rate limiting.
- Integrate automated security testing into GitHub Actions.
- Introduce an AI assistant layer with secure transaction retrieval.

## Key Learning Outcomes

- Understanding the difference between authentication and authorization.
- Identifying cross-customer data exposure.
- Implementing object-level authorization controls.
- Performing manual and automated API security testing.
- Developing reproducible security regression tests.

## Project Status

Core API implementation completed.

Manual security testing: 3/3 passed.

Automated security testing: 3/3 passed.

Secure authentication: Planned.

## Author

Adejoh Ebiloma

AI Application and API Security

## License

This project is licensed under the MIT License.

---

A functional API is not necessarily a secure API.
