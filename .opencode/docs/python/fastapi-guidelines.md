# FastAPI Guidelines

## Objective

This document defines the standards for building FastAPI services in this project.
The goal is to ensure consistency, maintainability, and production readiness.

---

## General Principles

* Keep endpoints **thin** (no business logic inside routes)
* Use **async/await** for I/O operations when possible
* Prefer **explicit code over implicit behavior**
* Design APIs to be **predictable and versioned**
* Follow **separation of concerns**

---

## Project Structure

```
app/
├── api/            # Routes (HTTP layer)
├── services/       # Business logic
├── repositories/   # Database access
├── models/         # ORM models
├── schemas/        # Pydantic models
└── core/           # Config, settings, utilities
```

---

## Routing Standards

### Use APIRouter

Each domain must define its own router.

```python
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])
```

### Keep endpoints simple

Good:

```python
@router.get("/{user_id}")
async def get_user(user_id: int):
    return await user_service.get_user(user_id)
```

Bad:

```python
@router.get("/{user_id}")
async def get_user(user_id: int):
    user = db.query(...)

    if not user:
        raise HTTPException(...)
    
    return user
```

---

## Dependency Injection

Use `Depends` for all external dependencies.

```python
from fastapi import Depends

@router.get("/")
async def list_users(service=Depends(get_user_service)):
    return await service.list_users()
```

Avoid global state.

---

## Pydantic Models

* Always use request/response models
* Never return raw ORM objects directly

```python
from pydantic import BaseModel

class UserResponse(BaseModel):
    id: int
    name: str
```

Enable response validation:

```python
@router.get("/", response_model=list[UserResponse])
```

---

## Error Handling

* Use custom exceptions for domain errors
* Map exceptions to HTTP responses in a centralized handler

Example:

```python
class UserNotFoundError(Exception):
    pass
```

```python
@app.exception_handler(UserNotFoundError)
async def handle_user_not_found(_, __):
    return JSONResponse(status_code=404, content={"error": "User not found"})
```

---

## Services Layer

* All business logic must live in services
* Services must be framework-agnostic when possible
* Services should be easily unit testable

Example:

```python
class UserService:
    async def get_user(self, user_id: int):
        return await self.repo.get_by_id(user_id)
```

---

## Repository Layer

* Only database access
* No business logic
* No HTTP concerns

---

## Performance Rules

* Avoid blocking calls in async routes
* Use pagination for all list endpoints
* Avoid N+1 queries
* Cache heavy reads when possible

---

## Security

* Never expose internal IDs if not required
* Validate all input via Pydantic
* Use authentication middleware for protected routes
* Never trust client-provided data

---

## API Design

* Use consistent naming conventions
* Prefer nouns over verbs in endpoints
* Version your API (`/v1/...`)
* Return meaningful HTTP status codes

Examples:

* `GET /users`
* `GET /users/{id}`
* `POST /users`
* `DELETE /users/{id}`

---

## Logging

* Log all errors with context
* Avoid logging sensitive data
* Use structured logging when possible

---

## Testing

* Unit test services first
* Integration test API routes
* Mock external dependencies
* Prefer pytest

---

## Golden Rule

If something can be enforced in the service layer instead of the route layer, it should be.
