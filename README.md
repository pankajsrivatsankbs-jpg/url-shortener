# URL Shortener API

A basic URL shortener API built with FastAPI and PostgreSQL.

## Tech Stack

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Alembic
- asyncpg

## How to Run

### 1. Create the PostgreSQL Database

Create a PostgreSQL database named:

```text
url_shortener
```

Make sure PostgreSQL is running on port `5432`.

### 2. Configure Environment Variables

Create a `.env` file in the project root:

```text
DATABASE_URL=postgresql+asyncpg://postgres:YOUR_PASSWORD@localhost:5432/url_shortener
```

Replace `YOUR_PASSWORD` with your PostgreSQL password.

### 3. Install Dependencies

From the project directory:

```bash
python -m pip install -r requirements.txt
```

### 4. Create the Database Tables

Run the Alembic migration:

```bash
python -m alembic upgrade head
```

### 5. Start the Application

```bash
python -m uvicorn app.main:app --reload
```

The API will run at:

```text
http://127.0.0.1:8000
```

Swagger API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### POST `/shorten`

Accepts a long URL and generates a unique short code.

Example request:

```json
{
  "url": "https://www.google.com"
}
```

Example response:

```json
{
  "short_code": "BCjnkc",
  "short_url": "http://localhost:8000/BCjnkc",
  "original_url": "https://www.google.com/"
}
```

### GET `/{short_code}`

Looks up the short code in PostgreSQL and redirects the client to the original URL.

Example:

```text
GET /BCjnkc
```

The API returns a `307 Temporary Redirect`.

If the short code does not exist, the API returns `404 Not Found`.

### GET `/health`

Returns:

```json
{
  "status": "ok"
}
```

## How the Application Works

The application follows a simple flow:

```text
Client
   |
   | POST /shorten
   v
FastAPI
   |
   | Validate URL
   v
Generate short code
   |
   | Store mapping
   v
PostgreSQL
   |
   v
Return short URL
```

The database stores:

```text
short_code → original_url
```

For example:

```text
BCjnkc → https://www.google.com/
```

When a client requests:

```text
GET /BCjnkc
```

FastAPI searches PostgreSQL for `BCjnkc`. If found, it returns a `307 Temporary Redirect` to the stored original URL.

## Project Structure

```text
url-shortener/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers/
│       └── urls.py
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
└── README.md
```

## Database

The `urls` table contains:

- `id` - Primary key
- `original_url` - Original URL
- `short_code` - Unique generated code
- `created_at` - Creation timestamp

Alembic is used to create and manage the database schema.