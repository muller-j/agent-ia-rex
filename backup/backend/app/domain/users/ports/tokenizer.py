from abc import ABC, abstractmethod


class Tokenizer(ABC):

    @abstractmethod
    def generate_access_token(self, claims: dict) -> str:
        """Génère un access token JWT (courte durée)."""
        ...

    @abstractmethod
    def generate_refresh_token(self, claims: dict) -> str:
        """Génère un refresh token JWT (longue durée)."""
        ...

    @abstractmethod
    def validate_token(self, token: str) -> dict:
        """Valide un token JWT et retourne les claims."""
        ...
