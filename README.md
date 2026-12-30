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

Target: http://127.0.0.1:5000

See [SCOPE.md](SCOPE.md) for the authorised testing scope.

## Security Findings
- AC-01: Role-Based Access Control
- IV-01: Login Input Validation
- INJ-01: SQL Injection Protection Review
- SM-01: Session Cookie Security
- LOG-01: Security Event Logging

See [findings.md](findings.md) for observations, remediation and retest results.

## Screenshots and Evidence
The screenshots directory contains evidence of application functionality and security testing.

## Local Setup
1. Clone this repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Set a secure environment variable:

   export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"

5. Start the application:

   ./run.sh

6. Open http://127.0.0.1:5000 in your browser.

## Testing Limitations
Testing was conducted in a local staging environment. Production deployment security and borrower-specific authorisation have not been assessed.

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
