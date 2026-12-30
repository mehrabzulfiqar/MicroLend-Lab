# MicroLend Security Findings

## AC-01: Missing Role-Based Access Control

**Category:** Broken Access Control

**Affected Component:** Dashboard

**Status:** Fixed

**Observation:**
The dashboard previously allowed every authenticated user to view borrower and loan records. A server-side role check was missing.

**Potential Impact:**
Authenticated users without administrator privileges could access borrower and loan records.

**Recommended Fix:**
Enforce server-side role-based authorization before displaying borrower and loan records. Borrower-level authorization should be assessed separately if borrower-specific access is introduced.

**Retest:**
- Admin account: Login successful; dashboard accessible.
- Normal user account: Login successful; admin dashboard denied.
- HTTP response: 403 Forbidden.
- Result: PASS.

## IV-01: Missing Login Input Validation

**Category:** Input Validation

**Affected Component:** Login

**Status:** Fixed

**Observation:**
Login form previously lacked server-side checks for empty fields and excessive input length.

**Remediation:**
Added server-side validation for required fields, maximum username length of 50 characters, and maximum password length of 128 characters.

**Retest:**
- Empty credentials: PASS
- Invalid credentials: PASS
- Username exceeding 50 characters: PASS
- Password exceeding 128 characters: PASS
- Result: PASS.

## INJ-01: SQL Injection Protection Review

**Category:** Injection

**Affected Component:** Login

**Status:** No vulnerability observed

**Observation:**
The login query uses SQLAlchemy ORM filtering rather than direct SQL string concatenation.

**Retest:**
- SQL-like input submitted in username field.
- Login bypass: Not successful.
- Response: Invalid username or password.
- Result: PASS.

**Recommendation:**
Continue using parameterized ORM queries and avoid constructing SQL queries through string concatenation.

## SM-01: Session Cookie Security Configuration

**Category:** Session Management

**Affected Component:** Flask Session

**Status:** Fixed

**Observation:**
The application previously used a predictable fallback SECRET_KEY when the environment variable was missing.

**Remediation:**
- Removed the predictable fallback secret.
- Application now requires SECRET_KEY.
- Enabled HttpOnly cookie attribute.
- Configured SameSite=Lax.
- Secure cookie flag remains disabled for local HTTP testing only.

**Retest:**
- SECRET_KEY requirement: PASS
- HttpOnly: PASS
- SameSite=Lax: PASS
- Old session invalidated after secret rotation: PASS
- Missing SECRET_KEY test: PASS (application startup blocked).

## LOG-01: Security Event Logging

**Category:** Security Logging and Monitoring

**Affected Component:** Login, Logout and Admin Dashboard

**Status:** Implemented and Retested

**Observation:**
Security event logging was added to record important authentication and access-control events.

**Remediation:**
- Added application logging to `logs/microlend.log`.
- Successful login events are recorded.
- Failed login attempts are recorded without passwords or usernames.
- Logout events are recorded.
- Unauthorized admin dashboard access attempts are recorded.

**Retest:**
- Admin login event recorded: PASS
- Logout event recorded: PASS
- Normal user login event recorded: PASS
- Unauthorized dashboard access warning recorded: PASS
- HTTP 403 response recorded: PASS

**Note:** Logging was verified in the local staging environment. Production monitoring has not been assessed.

## API-01: API Authentication and Access Control

**Category:** API Security

**Affected Components:** `/api/borrowers`, `/api/loans`

**Status:** Implemented and Retested

**Observation:**
The application provides borrower and loan API endpoints protected by administrator authentication and role-based access control.

**Security Controls:**
- Unauthenticated requests are rejected.
- Normal users cannot access administrator API data.
- Only authenticated administrators can retrieve API records.

**Retest Results:**
- Unauthenticated borrower request: HTTP 401 — PASS
- Normal user borrower request: HTTP 403 — PASS
- Admin borrower request: HTTP 200 — PASS
- Admin loan request: HTTP 200 — PASS
- Artificial borrower records returned: 5 — PASS
- Artificial loan records returned: 5 — PASS

**Recommendation:**
Continue enforcing authentication and role-based authorisation on all API endpoints.
