from datetime import datetime, timedelta, timezone

import jwt

from app.config import settings
from app.domain.users.ports.tokenizer import Tokenizer


class JWTTokenizer(Tokenizer):

    def generate_access_token(self, claims: dict) -> str:
        payload = claims.copy()
        payload["type"] = "access"
        payload["iat"] = datetime.now(timezone.utc)
        payload["exp"] = datetime.now(timezone.utc) + timedelta(
            minutes=settings.JWT_ACCESS_TOKEN_EXPIRE_MINUTES
        )
        return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

    def generate_refresh_token(self, claims: dict) -> str:
        payload = claims.copy()
        payload["type"] = "refresh"
        payload["iat"] = datetime.now(timezone.utc)
        payload["exp"] = datetime.now(timezone.utc) + timedelta(
            days=settings.JWT_REFRESH_TOKEN_EXPIRE_DAYS
        )
        return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

    def validate_token(self, token: str) -> dict:
        return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
