# FastAPI Course API

A small FastAPI application that serves a welcome message and course information from an in-memory data set.

## Requirements

- Python 3.8 or newer

## Setup

Create and activate a virtual environment, then install the dependencies:

### Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS / Linux

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the API

From the project directory, start the development server:

```bash
uvicorn main:app --reload
```

The API is available at <http://127.0.0.1:8000>. Interactive API documentation is available at <http://127.0.0.1:8000/docs>, with an alternative at <http://127.0.0.1:8000/redoc>.

## Endpoints

### `GET /hi`

Returns a welcome message.

```json
{"message": "Welcome to FastAPI"}
```

### `GET /example?courseid={id}`

Returns the course with the specified integer ID. For example:

```text
GET /example?courseid=101
```

A successful response contains the course name, tutor, duration, price, and category. If the ID is not in the course data, the API responds with:

```json
{"message": "Course not found"}
```

## Project files

- `main.py` — FastAPI application and route definitions
- `dict.py` — in-memory course data
- `requirements.txt` — Python dependencies
