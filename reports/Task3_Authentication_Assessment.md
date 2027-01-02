# MicroLend — Task 3 Authentication Security Assessment

**Intern:** Mehrab Zulfiqar  
**Project:** MicroLend Security Testing Lab  
**Date:** 02 January 2027  
**Scope:** Localhost staging lab only

## 1. Objective

Assess authentication mechanisms, login validation,
session handling and password security.

## 2. Tests Performed

1. Invalid login handling
2. Valid login handling
3. Five controlled failed login attempts
4. Unauthenticated dashboard access
5. Logout and session invalidation
6. Registration and password reset route availability
7. Password hashing verification
8. Session cookie configuration
9. Login input validation

## 3. Results

| Test | Result |
|---|---|
| Valid login | Passed |
| Invalid login | Rejected |
| Five failed attempts | No rate-limit response observed |
| Unauthenticated dashboard | Redirected with HTTP 302 |
| Logout | Session invalidated |
| Password hashing | Implemented |
| HttpOnly | Enabled |
| SameSite | Lax |
| Secure cookie flag | Disabled |
| Registration | Not implemented |
| Password reset | Not implemented |
| Input validation | Basic validation implemented |

## 4. Security Observations

### Observation 1: Rate Limiting

Five controlled failed login attempts returned HTTP 200.
No rate-limit response was observed during this test.

Recommendation:
Consider implementing appropriate login throttling.

### Observation 2: Secure Cookie Flag

SESSION_COOKIE_SECURE is False in the local HTTP lab.

Recommendation:
Enable Secure=True when deploying over HTTPS.

### Observation 3: Missing Authentication Features

Registration, password reset and change-password
routes were not found.

Classification:
Missing functionality, not a confirmed vulnerability.

### Supervisor-Requested Check: Session Invalidation After Password Change

**Result:** Not testable.

The application does not implement a password-change route.
Therefore, session invalidation after a password change
could not be tested.

**Status:** Not Applicable / Not Implemented.

This is recorded as missing functionality, not as a
confirmed vulnerability.

## 5. Existing Security Controls

- Passwords are hashed using Werkzeug.
- Password verification uses check_password_hash().
- HttpOnly cookie protection is enabled.
- SameSite=Lax is configured.
- Empty login fields are rejected.
- Username and password length limits are enforced.
- Unauthenticated dashboard requests are redirected.
- Logout clears the session.

## 6. Conclusion

The tested authentication controls showed several
positive security practices.

Further improvements are recommended for login
throttling and production cookie configuration.

No broad claim of complete security is made.
Results are limited to the tests documented above.

## 7. Testing Scope

All testing was performed against the fictional
MicroLend application running locally.

No external or real financial systems were tested.
