# API Authorization Security Lab
## Technical Security Case Study

**Project focus:** BOLA prevention, JWT authentication and transaction ownership validation  
**Technology:** Python, FastAPI, Pytest, HTTPX and JWT  
**Repository:** https://github.com/uyoh54321/api-authorization-security-lab

---

## 1. Executive Summary

This project demonstrates practical API security testing and remediation in a simulated financial transaction application.

The primary security focus was Broken Object-Level Authorization (BOLA), an API vulnerability in which users may gain unauthorized access to resources belonging to other users.

The project involved implementing JWT authentication, enforcing transaction ownership validation and verifying the security controls through automated tests.

## 2. Security Objectives

The project addressed two major security objectives:

1. Prevent customers from accessing transactions belonging to other customers.
2. Ensure protected API endpoints reject requests without valid authentication credentials.

The work relates to:

- OWASP API1:2023 – Broken Object Level Authorization.
- OWASP API2:2023 – Broken Authentication.

## 3. Vulnerability and Security Analysis

### Broken Object-Level Authorization

An API that authenticates users but fails to verify resource ownership may expose one customer's financial information to another customer.

The security requirement was that transaction access must depend on the authenticated customer's identity and verified ownership of the requested transaction.

### Authentication weaknesses

Protected endpoints must not accept requests with missing, invalid, expired or tampered authentication tokens.

## 4. Security Implementation

### JWT Authentication

The application was updated to include:

- A login endpoint.
- JWT-based authentication.
- Token expiration.
- Verification of credentials during login.
- Environment-variable management of the JWT signing secret.

The signing secret was not hardcoded into the application.

### Transaction Ownership Validation

The protected transaction endpoint uses the authenticated customer's identity obtained from the verified JWT.

Before returning transaction information, the application checks whether the requested transaction belongs to that customer.

Unauthorized and nonexistent transactions return a not-found response.

This prevents authorization decisions from relying on an identity supplied directly by the API caller.

## 5. Automated Security Testing

Automated asynchronous security tests were implemented using Pytest, HTTPX and FastAPI.

### Authentication tests

1. Successful login.
2. Incorrect password.
3. Nonexistent user.
4. Missing password.

### Authorization tests

1. Authorized transaction access.
2. Unauthorized transaction access.
3. Nonexistent transaction.
4. Missing token.
5. Invalid token.
6. Expired token.
7. Tampered token.

### Test results

| Measurement | Result |
|---|---:|
| Total tests | 11 |
| Passed | 11 |
| Failed | 0 |

All 11 automated tests passed on the `main` branch.

## 6. Security Outcomes

The project demonstrates:

- How JWT authentication protects sensitive API endpoints.
- Why authorization should rely on verified user identity.
- How transaction ownership validation helps prevent BOLA.
- How automated tests can verify authentication and authorization behaviour.

## 7. Technology Stack

- Python
- FastAPI
- Pytest
- HTTPX
- JWT
- GitHub Codespaces
- Git and GitHub

## 8. Limitations and Future Improvements

This project is a security lab and demonstration, not a production financial application.

Potential improvements include:

- Database-backed user and transaction storage.
- Stronger password and account-management controls.
- JWT key rotation and improved token lifecycle management.
- Integration testing against persistent storage.
- Independent security review and validation.

## 9. Conclusion

This project provided practical experience in API authentication, authorization enforcement, BOLA remediation and automated security testing.

It demonstrates the process of identifying an access-control security requirement, implementing protective controls and verifying expected behaviour through automated testing.

## 10. Evidence

The following evidence supports the implementation:

- [GitHub repository](https://github.com/uyoh54321/api-authorization-security-lab)
- Application source code.
- Authentication and authorization test files.
- Automated test results showing 11 passing tests.
- Project README.

