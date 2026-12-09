# API-to-API Integration

An asynchronous Python project that integrates two REST API endpoints by fetching, validating, transforming, and sending data.

## Overview

The application retrieves users from a Source API, validates incoming data using Pydantic, transforms it into a target schema, and sends the resulting payload to a Target API.

The project uses JSONPlaceholder as both the source and target API. The POST endpoint simulates resource creation and does not persist submitted data.

## Tech Stack

- **Python** — core application
- **HTTPX** — asynchronous HTTP requests
- **Pydantic** — data validation and serialization
- **Pytest** — automated testing
- **Logging** — application and HTTP operation logging
- **python-dotenv** — environment configuration

## Architecture

```text
api-to-api/
│
├── api_integration/
│   ├── main.py
│   ├── source_client.py
│   ├── target_client.py
│   ├── models.py
│   ├── mapper.py
│   ├── logger.py
│   └── settings.py
│
├── tests/
│   ├── ...
│
├── .env.example
├── .gitignore
└── requirements.txt
```

## Workflow

1. Create an asynchronous HTTP client.
2. Fetch users from the Source API.
3. Validate the response using Pydantic.
4. Transform source data into the target schema.
5. Send transformed data to the Target API.
6. Handle HTTP and validation errors.
7. Log integration events and processing statistics.

## Key Features

- Asynchronous HTTP communication with `httpx.AsyncClient`.
- Connection pooling and configurable connection limits.
- Request timeouts and retry