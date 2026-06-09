# Python Coding Standards

## Naming

Classes:

* PascalCase

Functions:

* snake_case

Variables:

* snake_case

Constants:

* UPPER_CASE

Private methods:

* _leading_underscore

## Typing

Always use type hints.

Good:

```python
def get_user(user_id: int) -> User:
    ...
```

Bad:

```python
def get_user(user_id):
    ...
```

## Imports

Standard library first.

Third-party libraries second.

Application imports last.

Example:

```python
import os
from datetime import datetime

from fastapi import APIRouter

from app.services.user_service import UserService
```

## Functions

* Small and focused.
* Single responsibility.
* Avoid more than 3 levels of nesting.

## Exceptions

Prefer explicit exceptions.

Good:

```python
raise UserNotFoundError(user_id)
```

Bad:

```python
raise Exception("User not found")
```

## Documentation

Public functions should include concise docstrings.

## Testing

* Prefer pytest.
* Test business logic first.
* Mock external dependencies.
