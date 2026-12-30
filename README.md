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

## Security Testing Progress

Security testing is planned as part of this project. Findings, severity assessments, remediation steps, and retest results will be documented in `findings.md` as testing progresses.
## Screenshots and Evidence
The screenshots directory contains evidence of application functionality and security testing.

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
