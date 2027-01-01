# MicroLend Security Testing Lab

## Project Overview

MicroLend is a fictional microfinance staging application developed for cybersecurity testing and learning.

The project focuses on authentication, access control, input validation, SQL injection protection, session security, and security event logging.

## Technology Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite
- Kali Linux

## Project Scope

All testing is performed locally against the fictional staging application using artificial sample data.

**Target:** `http://127.0.0.1:5000`

See [SCOPE.md](SCOPE.md) for the authorised testing scope.

## Security Testing Progress

Security testing is being conducted in the local MicroLend staging environment.

Task 2 focuses on identifying suspicious activity in application logs, analysing attacker patterns, and documenting the relevant evidence.

## Task 2 — Find the Attack in the Lab Logs

### 1. Failed Login Attempts

**Log Evidence:**

```text
WARNING - Failed login attempt: username='test_attacker' source_ip=127.0.0.1
```

**Analysis:**

The application recorded an unsuccessful login attempt, including the submitted username and source IP address.

**Security Meaning:**

Repeated failed login attempts may indicate password guessing or brute-force activity.

**Suggested Defensive Control:**

Apply login rate limiting, monitoring, and temporary throttling for repeated failures.

### 2. Unauthorized Dashboard Access

**Log Evidence:**

```text
GET /dashboard HTTP/1.1" 302
```

**Analysis:**

An unauthenticated request attempted to access the dashboard. The application returned HTTP 302 and redirected the request to the login page.

**Security Meaning:**

The application prevented unauthenticated dashboard access.

**Suggested Defensive Control:**

Enforce authentication checks on protected routes and deny access when a valid session is missing.

### 3. Suspicious SQL-Injection-Style Input

**Log Evidence:**

```text
GET /?search='%20OR%20'1'%3D'1 HTTP/1.1" 200
```

**Analysis:**

A request containing SQL-injection-style input was recorded in the application access log.

The HTTP 200 response confirms that the application returned a response. It does not prove successful SQL injection.

**Suggested Defensive Control:**

Validate input and use parameterized database queries. Monitor suspicious input patterns.

## Log Analysis Commands

The following commands were used to identify suspicious activity.

### Grep Command

```bash
grep -Ei "Failed login|GET /dashboard|search=" logs/microlend.log
```

### Date-Specific Grep Command

```bash
grep '2026-12-31' logs/microlend.log | grep -Ei "Failed login|GET /dashboard|search="
```

### AWK Command

```bash
awk '/2026-12-31/ && /Failed login|GET \/dashboard|search=/' logs/microlend.log
```

These commands filter relevant log entries and help identify suspicious activity.

## Reproducing Task 2 Evidence

### Step 1 — Start the Lab

```bash
cd ~/MicroLend-Lab
./run.sh
```

### Step 2 — Simulate a Failed Login

```bash
curl -i -X POST http://127.0.0.1:5000/login \
-d "username=test_attacker&password=WrongPassword123"
```

### Step 3 — Test Unauthorized Dashboard Access

```bash
curl -i http://127.0.0.1:5000/dashboard
```

Expected result: HTTP 302 redirect to the login page.

### Step 4 — Submit Suspicious Search Input

```bash
curl -i "http://127.0.0.1:5000/?search=%27%20OR%20%271%27%3D%271"
```

This reproduces a suspicious input pattern for log analysis. It does not establish a successful SQL injection vulnerability.

### Step 5 — Review Application Logs

```bash
tail -15 logs/microlend.log
```

Use the grep and AWK commands above to filter the recorded events.

## Screenshots and Evidence

The `screenshots/` directory contains evidence of application functionality and security testing.

## Local Setup

1. Clone this repository and enter the project directory.
2. Run the lab with one command:

```bash
./run.sh
```

The startup script creates the virtual environment if needed, installs dependencies, configures a local secret key, prepares the sample data, and starts the application.

Open the following address in your browser:

`http://127.0.0.1:5000`

## Testing Limitations

Testing was conducted in a local staging environment using artificial sample data.

The suspicious search request was identified through access logs. Successful SQL injection was not demonstrated by this test.

Production deployment security and borrower-specific authorisation have not been assessed as part of this log-analysis exercise.

## Disclaimer

This project is an educational security testing lab. It is not a real financial service.

## Backup and Rollback

See [RESET.md](RESET.md) for local database snapshot and restoration instructions.

## API Endpoints

The local staging application provides:

- `GET /health` – Application health status.
- `GET /api/borrowers` – Borrower records (admin authentication required).
- `GET /api/loans` – Loan records (admin authentication required).

### API Access Control

- Unauthenticated requests receive HTTP 401.
- Non-admin users receive HTTP 403.
- Authenticated administrators receive HTTP 200.

Both API endpoints were tested using five artificially generated borrower and loan records.

### Task 2 — Raw Log Evidence

The relevant application log entries are preserved in:

`evidence/task2_attack_log_excerpt.txt`

This excerpt contains four entries documenting:
- Two failed login attempts.
- One unauthenticated dashboard request.
- One suspicious SQL-like search input.

The excerpt uses synthetic test data and localhost source IP `127.0.0.1`. Passwords are not included. The HTTP 200 response for the search request is not evidence of successful SQL injection.

### Task 2 Screenshot Index

The following screenshots document the Task 2 testing and analysis:

1. `screenshots/Task2_01_failed_login_logs.png.jpeg` — Failed login log evidence.
2. `screenshots/Task2_02_failed_login_browser.png.jpeg` — Failed login browser response.
3. `screenshots/Task2_03_dashboard_access_logs.png.jpeg` — Dashboard access log evidence.
4. `screenshots/Task2_04_three_attack_patterns.png.jpeg` — Three identified log patterns.
5. `screenshots/Task2_05_awk_analysis.png.jpeg` — AWK log analysis output.


### Regenerating the Sanitized Log Excerpt

Run this command from the project root:

```bash
awk '/2026-12-31/ && /Failed login|GET \/dashboard|search=/' logs/microlend.log > evidence/task2_attack_log_excerpt.txt
```

This regenerates the four relevant test events from the local application log.
