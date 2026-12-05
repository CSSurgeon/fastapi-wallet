# FastAPI Wallet

A personal finance REST API: users keep wallets in different currencies, record income and expenses, transfer money between wallets with currency conversion, and see their total balance.

Built as a learning project to practise a layered backend architecture with FastAPI and SQLAlchemy.

## Features

- Users and per-user wallets — each user sees only their own wallets
- Multi-currency wallets: `UZS`, `USD`, `EUR`
- Income and expense operations with balance checks
- Transfers between wallets with automatic currency conversion
- Total balance across all wallets, converted to UZS
- Live exchange rates from an external API, with fallback rates and logging if the API is unavailable
- Money stored as `Decimal` / `Numeric(18, 4)` — no floating-point errors
- Automated tests with an isolated test database

## Tech Stack

- **Python**, **FastAPI**
- **SQLAlchemy 2.0** (ORM, `Mapped` / `mapped_column`) + **SQLite**
- **Pydantic v2** — request/response schemas and validation
- **aiohttp** — async requests to the exchange-rate API
- **pytest** + FastAPI `TestClient`

## Architecture

```
app/
├── api/v1/        # Routers: HTTP layer (requests, responses, status codes)
├── service/       # Business logic: balance checks, currency conversion
├── repository/    # Database queries only
├── schemas.py     # Pydantic schemas (API contract)
├── enum.py        # Currency and operation types
└── main.py        # App entry point, router registration
tests/             # pytest tests with a separate test database
```

A request flows **router → service → repository → database**. The database session is provided through dependency injection (`Depends(get_db)`), which also lets the tests swap in a test database via `app.dependency_overrides`.

## API Endpoints

All endpoints are prefixed with `/api/v1` and require an `Authorization: Bearer <token>` header.

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| POST | `/wallets` | Create a wallet |
| GET | `/wallets` | List the current user's wallets |
| GET | `/balance` | Total balance of all wallets, converted to UZS |
| POST | `/operations/income` | Add income to a wallet |
| POST | `/operations/expense` | Record an expense (fails if funds are insufficient) |
| POST | `/operations/transfer` | Transfer between two wallets with conversion |
| GET | `/operations` | List operations, with wallet and date filters |

Full interactive documentation is available at `/docs` once the server is running.

## Authentication

Authentication is **intentionally simplified** for this learning project: the bearer token is the user's login. This is not secure for production use — replacing it with JWT (signed tokens with expiry) is the next item on the roadmap.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/CSSurgeon/fastapi-wallet.git
cd fastapi-wallet
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Interactive docs: http://127.0.0.1:8000/docs

The SQLite database file is created automatically on first start.

## Running Tests

```bash
pytest -v
```

Tests run against a separate `test.db`. Tables are created before and dropped after each test, so every test starts from a clean state. The tests cover expenses, validation of negative amounts, and a security check that a user cannot see other users' wallets.

## Roadmap

- [x] Layered architecture (routers / services / repositories)
- [x] Multi-currency wallets and transfers
- [x] Tests with an isolated test database
- [ ] JWT authentication
- [ ] Alembic migrations instead of `create_all`
- [ ] Round displayed balances with `Decimal.quantize`
- [ ] More tests: transfers, cross-currency conversion, date filters
