
# Wiremit Transfers API

A REST API for managing USD transfers to saved recipients.

## Features

- Customer and recipient management through database relationships.
- Transfer amounts between $10 and $1,000.
- Transfer fee of 3%, with a minimum fee of $2.
- Transfer statuses: PENDING, PAID, FAILED and CANCELLED.
- Create, retrieve and cancel transfers.
- List customer transfers with optional status filtering.
- PostgreSQL database.
- Docker and Docker Compose support.
- Automated tests using pytest and GitHub Actions.

## Technology Stack

- Python 3.12
- FastAPI
- PostgreSQL 16
- SQLAlchemy
- Pydantic
- Docker
- Pytest

## Requirements

- Docker Desktop
- Docker Compose

## Setup and Installation

1. Clone this repository.

2. Create your environment file:

   Copy `.env.example` to `.env`.

3. Set a secure `POSTGRES_PASSWORD` in `.env`.

4. Start the application:

   ```bash
   docker compose up --build
   ```

5. Open the API documentation:

   http://localhost:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Health check |
| POST | /transfers | Create transfer |
| GET | /transfers/{id} | Retrieve transfer |
| PATCH | /transfers/{id}/cancel | Cancel pending transfer |
| GET | /customers/{id}/transfers | List customer transfers |

## Transfer Fee Calculation

The transfer fee is calculated as:

`Maximum of $2 or 3% of transfer amount`

Examples:

| Amount | Fee |
|---:|---:|
| $10 | $2 |
| $50 | $2 |
| $100 | $3 |
| $1,000 | $30 |

## Running Tests

Run tests locally:

```bash
python -m pytest -v
```

GitHub Actions automatically runs tests on pushes and pull requests to the main or master branch.

## Database

The PostgreSQL database is initialized using `schema.sql`, which creates the required tables and inserts sample records.

## Design Decisions

- PostgreSQL provides relational data integrity.
- A composite foreign key ensures recipients belong to the correct customer.
- Decimal values are used for financial calculations to avoid floating-point rounding errors.
- Transfer cancellation is restricted to PENDING transfers.
- Docker Compose provides a repeatable application and database environment.

## Future Improvements

- Add authentication and authorization.
- Implement pagination for transfer history.
- Add structured application logging.
- Integrate a real payment processing service.

## Author

Mdumiseni Ncube
