# User Authentication API

A modern, secure FastAPI-based REST API for user authentication. Built with JWT tokens, bcrypt password hashing, and SQLAlchemy ORM. Containerized with Docker for easy deployment.

## Features

- 🔐 **Secure Authentication**: JWT token-based authentication with industry-standard algorithms
- 🔑 **Password Security**: Bcrypt hashing for password security
- 📧 **Email Validation**: Built-in email validation using Pydantic
- 📦 **Database**: SQLAlchemy ORM with configurable database support
- 🐳 **Docker Ready**: Docker and Docker Compose configurations included
- ⚡ **FastAPI**: Modern, fast Python web framework with automatic API documentation
- 🔄 **Database Migrations**: Automatic database schema creation on startup

## Quick Start

### Prerequisites

- Python 3.10 or higher
- Docker & Docker Compose (optional, for containerized deployment)
- MySQL or compatible database

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd user_auth_api
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root:
   ```
   DATABASE_URL=mysql://username:password@localhost:3306/auth_db
   SECRET_KEY=your-super-secret-key-change-this
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

### Docker Deployment

1. **Build and run with Docker Compose**
   ```bash
   docker-compose up --build
   ```

2. **Access the API**
   ```
   http://localhost:8000
   ```

## API Endpoints

### Authentication Routes

#### Sign Up
- **Endpoint**: `POST /signup`
- **Description**: Create a new user account
- **Request Body**:
  ```json
  {
    "name": "John Doe",
    "email": "john@example.com",
    "password": "securepassword"
  }
  ```
- **Response** (201 Created):
  ```json
  {
    "message": "User created successfully",
    "user_id": 1,
    "email": "john@example.com"
  }
  ```
- **Possible Errors**:
  - `400`: Email already registered

#### Login
- **Endpoint**: `POST /login`
- **Description**: Authenticate and receive JWT access token
- **Request Body**:
  ```json
  {
    "email": "john@example.com",
    "password": "securepassword"
  }
  ```
- **Response** (200 OK):
  ```json
  {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer"
  }
  ```
- **Possible Errors**:
  - `400`: Invalid email or password

### User Routes

#### List Users
- **Endpoint**: `GET /`
- **Description**: Get basic endpoint information
- **Response**:
  ```json
  {
    "message": "Users endpoint working"
  }
  ```

## Project Structure

```
user_auth_api/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database configuration and session management
│   ├── models.py            # SQLAlchemy ORM models
│   ├── schemas.py           # Pydantic request/response schemas
│   ├── security.py          # Authentication and password utilities
│   └── routers/
│       ├── auth.py          # Authentication endpoints (signup, login)
│       └── users.py         # User management endpoints
├── Dockerfile               # Docker container configuration
├── docker-compose.yml       # Docker Compose setup
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Database Schema

### Users Table

```
Field       | Type         | Constraints
------------|--------------|--------------------------------------------------
id          | Integer      | Primary Key, Auto-increment
name        | String(100)  | Not null
email       | String(100)  | Unique, Not null, Indexed
password    | String(255)  | Not null (bcrypt hashed)
created_at  | DateTime     | Auto-populated on insert
updated_at  | DateTime     | Auto-populated on insert/update
```

## Security Features

- **Password Hashing**: All passwords are hashed using bcrypt before storage
- **JWT Tokens**: Stateless authentication using JSON Web Tokens
- **Email Validation**: Email addresses validated against RFC standards
- **SQL Injection Prevention**: Parameterized queries via SQLAlchemy
- **Password Verification**: Secure password comparison to prevent timing attacks

## Configuration

Key environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection string | Required |
| `SECRET_KEY` | JWT signing key | Required |
| `ALGORITHM` | JWT algorithm | HS256 |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | 30 |

## API Documentation

Once the server is running:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Development

### Running Tests (if available)
```bash
pytest
```

### Code Quality
Install dev dependencies:
```bash
pip install -r requirements-dev.txt
```

### Database Connection

The application includes automatic database connection retry logic:
- Attempts connection up to 30 times with 2-second intervals
- Automatically creates tables on successful connection
- Useful for waiting for database startup in Docker environments

## Troubleshooting

### Database Connection Errors
- Ensure MySQL/database is running and accessible
- Verify `DATABASE_URL` environment variable is correctly set
- Check database credentials and permissions

### Token Expiration
- Tokens expire after the configured time (default: 30 minutes)
- Users need to login again to get a fresh token

### Port Already in Use
- Change the port in the startup command: `uvicorn app.main:app --port 8001`

## License

This project is provided as-is. Modify and use as needed for your application.

## Support

For issues or questions, please create an issue in the repository.
