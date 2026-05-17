# User Management Backend

This is a complete backend application for a User Management System built with Python, Flask, SQLAlchemy, Microsoft SQL Server, and an N-Tier Clean Architecture.

## 📁 Project Structure

The project follows a highly modular, clean architecture design:

```
project_root/
│
├── app/                      # Main application source code
│   ├── main.py               # Application factory and entry point
│   ├── core/                 # Centralized configuration (e.g., loading .env variables)
│   ├── api/routes/           # API Endpoints (Flask Blueprints) - receives requests and returns responses
│   ├── services/             # Business logic layer - handles orchestrating data between schemas and repositories
│   ├── repositories/         # Data Access layer - handles direct interactions with the MS SQL database
│   ├── models/               # SQLAlchemy ORM database models mapping logic to DB tables
│   ├── schemas/              # Pydantic schemas for data validation and API request/response serialization
│   ├── db/                   # Database session, engine setup, and connection handling
│   ├── middleware/           # Flask middleware (e.g., request and response logging)
│   ├── auth/                 # Authentication utilities, JWT encoding/decoding, and decorators
│   ├── exceptions/           # Global exception and error handlers
│   └── utils/                # General shared utility functions
│
├── tests/                    # Pytest framework containing automated tests (in-memory SQLite)
├── migrations/               # Alembic database migration environment and history scripts
├── .env                      # Environment variables defining credentials and settings
├── alembic.ini               # Alembic configuration defining the database connection for migrations
├── requirements.txt          # Python pip dependencies
├── Dockerfile                # Instructions to build the backend Docker image containing MS ODBC drivers
└── docker-compose.yml        # Multi-container orchestration to spin up the web app alongside an MS SQL Server
```

---

## ⚙️ Step-by-Step Project Setup

### Option A: Running via Docker (Recommended)

Running via Docker spins up both the Flask backend app and a Microsoft SQL Server database securely in an isolated environment.

1. **Prerequisites:** Ensure you have [Docker](https://www.docker.com/products/docker-desktop) installed and running.
2. **Review Config:** Check the `.env` and `docker-compose.yml` to verify the `DATABASE_URL` (it is pre-configured to connect the Flask app to the internal `db` container on port 1433).
3. **Build & Run:** Open your terminal in the project root directory and run:
   ```bash
   docker-compose up --build
   ```
4. **Initialize Database:** During the first startup, you may need to apply the schemas. In a separate terminal, connect to the web container to run Alembic:
   ```bash
   docker-compose exec web alembic revision --autogenerate -m "Initial Migration"
   docker-compose exec web alembic upgrade head
   ```
   *(Note: The app will now be running at `http://localhost:5000`)*

---

### Option B: Running Locally (Without Docker)

Running locally requires Python 3.10+ and a natively installed SQL Server instance or ODBC Driver.

1. **Install MS SQL ODBC Driver:** Ensure you have the `ODBC Driver 17 for SQL Server` installed on your Windows machine.
2. **Create a Virtual Environment:**
   Run the following commands in the project root to create and activate a Python virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
3. **Install Dependencies:**
   Install backend packages:
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure Database:**
   Ensure you have a SQL Server running on your host machine. Open the `.env` file and update your `DATABASE_URL` to point to it. For Windows Authentication, the string looks like:
   ```
   DATABASE_URL=mssql+pyodbc://localhost/UserDB?driver=ODBC+Driver+17+for+SQL+Server&Trusted_Connection=yes
   ```
5. **Run Migrations:**
   Apply database schemas using Alembic:
   ```bash
   alembic revision --autogenerate -m "Initial Migration"
   alembic upgrade head
   ```
6. **Start the App:**
   Boot up the Flask development server:
   ```bash
   python app/main.py
   ```
   *(Note: The app will be running at `http://localhost:5000`)*

---

## 🧪 Running Tests

A suite of unit tests has been set up with Pytest. It uses an in-memory SQLite database, so you don't need MS SQL running to test core logic.

Run the tests inside your active virtual environment context:
```bash
python -m pytest tests/
```
