# ML Experiment Tracking API

FastAPI-based REST API for tracking machine learning experiments.

> **Learning Project** - Built to learn FastAPI, SQLModel, and REST API development.


## API Documentation

<img width="1451" height="892" alt="Image" src="https://github.com/user-attachments/assets/312d3b38-16dc-41eb-9d68-a0d7d9661853" />

*Interactive API documentation available at http://localhost:8000/docs*


## Setup

### Option 1: Using `uv` (recommended)

1. Install dependencies:

```bash
uv sync
```

2. Run the API:

```bash
uv run uvicorn app.main:app --reload
```

### Option 2: Using venv + pip

1. Create virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

2. Install dependencies:

```bash
pip install -e .
```

3. Run the API:

```bash
uvicorn app.main:app --reload
```

### Environment Variables

Create a `.env` file:

```env
DATABASE_URL="postgresql://user:password@localhost:5432/db_name"
SECRET_KEY="change_me_to_a_secure_random_string"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=15
```

---

## Testing with Fake Data

To populate the database with fake data for testing GET routes:

```bash
python populate_db.py
```

This will create sample users, projects, and experiments. All test users have password: `password`

## Endpoints

**Auth:**

- `POST /auth/sign-up` - Register
- `POST /auth/sign-in` - Login

**Projects:**

- `GET /projects/` - List projects
- `POST /projects/` - Create project
- `GET /projects/{id}` - Get project
- `DELETE /projects/{id}` - Delete project

**Experiments:**

- `POST /experiments/{project_id}/experiments` - Create experiment
- `GET /experiments/{project_id}/experiments` - List experiments
- `GET /experiments/{id}` - Get experiment
