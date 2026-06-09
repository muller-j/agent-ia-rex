from abc import ABC, abstractmethod


class PasswordHasher(ABC):

    @abstractmethod
    def hash(self, plain: str) -> str:
        """Hash un mot de passe en clair."""
        ...

    @abstractmethod
    def verify(self, plain: str, hashed: str) -> bool:
        """Vérifie qu'un mot de passe en clair correspond au hash."""
        ...
