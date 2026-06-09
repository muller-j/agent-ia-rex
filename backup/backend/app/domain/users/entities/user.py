from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import UUID, uuid4

from app.domain.users.entities.email_address import EmailAddress


@dataclass
class User:
    id: UUID = field(default_factory=uuid4)
    email: EmailAddress | None = None
    hashed_password: str = ""
    name: str = ""
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
