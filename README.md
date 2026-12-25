# Product Preview API

## Assignment W4S1

A simple FastAPI application that validates product information using Pydantic and returns a product preview without storing data.

## Features

- POST endpoint for product previews.
- Input validation using Pydantic models.
- Required title with length between 1 and 60 characters.
- Required price greater than zero.
- Optional category, defaulting to None.
- Boolean in_stock field, defaulting to True.
- Demo product ID of 1.
- HTTP 422 responses for invalid input.
- Interactive API documentation using Swagger UI.

## Technologies

- Python
- FastAPI
- Pydantic
- Uvicorn

## Project Structure

```text
product_preview_api/
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── evidence/
    ├── valid_response.png
    ├── empty_title_422.png
    ├── missing_price_422.png
    ├── zero_price_422.png
    ├── negative_price_422.png
    └── invalid_boolean_422.png
```

## Installation

Clone the repository:

```powershell
git clone <repository-url>
cd product_preview_api
```

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Run the Application

```powershell
python -m uvicorn main:app --reload
```

Open Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoint

### POST /products/preview

Accepts product information, validates the request and returns a preview.

No database is used, and no product information is stored.

### Valid Request

```json
{
  "title": "Notebook",
  "price": 120
}
```

### Successful Response

HTTP 200 OK

```json
{
  "id": 1,
  "title": "Notebook",
  "price": 120.0,
  "category": null,
  "in_stock": true
}
```

## Pydantic Models

### ProductCreate

The input model validates incoming JSON data.

| Field | Type | Validation |
|---|---|---|
| title | str | Required, 1–60 characters |
| price | float | Required, greater than 0 |
| category | str or None | Optional, default None |
| in_stock | bool | Optional, default True |

### ProductRead

The response model defines the output returned by the API.

It contains:

- id: integer, demo value 1
- title: string
- price: float
- category: string or None
- in_stock: Boolean

### Input Model vs Response Model

ProductCreate defines the information the client must provide.

ProductRead defines the information returned to the client.

The response includes an additional `id` field, which is not required in the request.

## Why Type Hints Alone Do Not Validate Data

Python type hints describe the expected data types but do not automatically enforce them at runtime.

Pydantic uses type hints to perform runtime validation.

For example:

```python
title: str = Field(..., min_length=1, max_length=60)
price: float = Field(..., gt=0)
```

The Field constraints ensure that:

- The title contains between 1 and 60 characters.
- The price is greater than zero.

FastAPI uses Pydantic to validate incoming request bodies and returns HTTP 422 when validation fails.

## Validation Tests

| Test | Expected HTTP Status |
|---|---|
| Valid product | 200 |
| Empty title | 422 |
| Missing price | 422 |
| Price equal to zero | 422 |
| Negative price | 422 |
| Invalid Boolean | 422 |

## Swagger UI Evidence

Screenshots of the successful request and five validation errors are available in the `evidence/` folder.

### Valid Response

![Valid Response](evidence/valid_response.png)

### Empty Title

![Empty Title](evidence/empty_title_422.png)

### Missing Price

![Missing Price](evidence/missing_price_422.png)

### Zero Price

![Zero Price](evidence/zero_price_422.png)

### Negative Price

![Negative Price](evidence/negative_price_422.png)

### Invalid Boolean

![Invalid Boolean](evidence/invalid_boolean_422.png)

## Assignment Scope

This project demonstrates:

- FastAPI request body validation.
- Pydantic input and response models.
- Field constraints and default values.
- HTTP 422 validation errors.
- Swagger UI documentation.

This is a preview-only API.

No database, CRUD operations or persistent storage are implemented.