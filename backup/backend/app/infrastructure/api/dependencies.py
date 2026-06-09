from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.domain.users.ports.password_hasher import PasswordHasher
from app.domain.users.ports.tokenizer import Tokenizer
from app.domain.users.ports.user_repository import UserRepository
from app.infrastructure.auth.bcrypt_password_hasher import BcryptPasswordHasher
from app.infrastructure.auth.jwt_tokenizer import JWTTokenizer
from app.infrastructure.database.connection import get_session
from app.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository

security = HTTPBearer()


def get_password_hasher() -> PasswordHasher:
    return BcryptPasswordHasher()


def get_tokenizer() -> Tokenizer:
    return JWTTokenizer()


def get_user_repository(session: Session = Depends(get_session)) -> UserRepository:
    return SQLAlchemyUserRepository(session)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    tokenizer: Tokenizer = Depends(get_tokenizer),
    user_repository: UserRepository = Depends(get_user_repository),
) -> dict:
    """Valide le token JWT et retourne les informations de l'utilisateur."""
    token = credentials.credentials
    try:
        payload = tokenizer.validate_token(token)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token invalide ou expiré.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    if payload.get("type") != "access":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token non autorisé.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    user_id = payload.get("sub")
    user = user_repository.find_by_id(user_id)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Utilisateur introuvable.",
        )

    return user
