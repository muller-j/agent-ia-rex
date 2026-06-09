from abc import ABC, abstractmethod

from app.domain.users.entities.email_address import EmailAddress
from app.domain.users.entities.user import User


class UserRepository(ABC):

    @abstractmethod
    def find_by_email(self, email: EmailAddress) -> User | None:
        """Recherche un utilisateur par email."""
        ...

    @abstractmethod
    def find_by_id(self, user_id: str) -> User | None:
        """Recherche un utilisateur par son ID."""
        ...

    @abstractmethod
    def save(self, user: User) -> User:
        """Sauvegarde un utilisateur (création ou mise à jour)."""
        ...
