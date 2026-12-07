# API-to-API User Integration

A Python project that demonstrates synchronization of user data between two REST APIs.

## Overview

The application retrieves users from a Source API, validates incoming data using Pydantic, transforms it into the Target API format, and sends it using HTTP POST requests.

## Tech Stack

- Python
- Requests
- Pydantic
- REST API
- JSON
- python-dotenv

## Architecture

1. **Source Client** — retrieves users from the Source API.
2. **Validation** — validates incoming data using Pydantic models.
3. **Mapper** — transforms source data into the target format.
4. **Target Client** — sends transformed data to the Target API.
5. **Main** — orchestrates the integration workflow.

## Project Structure

```text
api_integration/
├── main.py
├── source_client.py
├── target_client.py
├── models.py
└── mapper.py
```

## APIs

**Source API:** JSONPlaceholder — `GET /users`

**Target API:** JSONPlaceholder — `POST /posts`

Note: JSONPlaceholder simulates resource creation. POST requests do not permanently store data.

## Installation

```bash
git clone YOUR_REPOSITORY_URL
cd api_to_api

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a template.

## Usage

```bash
python -m api_integration.main
```

## Learning Objectives

- REST API integration
- HTTP client implementation
- Pydantic data validation
- Data mapping and transformation
- Error handling
- Modular Python architecture