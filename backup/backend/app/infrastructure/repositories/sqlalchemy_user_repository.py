from uuid import UUID

from sqlalchemy.orm import Session

from app.domain.users.entities.email_address import EmailAddress
from app.domain.users.entities.user import User
from app.domain.users.ports.user_repository import UserRepository
from app.infrastructure.database.models import UserModel


class SQLAlchemyUserRepository(UserRepository):

    def __init__(self, session: Session):
        self.session = session

    def find_by_email(self, email: EmailAddress) -> User | None:
        user_model = (
            self.session.query(UserModel)
            .filter(UserModel.email == str(email))
            .first()
        )
        return self._to_entity(user_model) if user_model else None

    def find_by_id(self, user_id: str) -> User | None:
        user_model = (
            self.session.query(UserModel)
            .filter(UserModel.id == user_id)
            .first()
        )
        return self._to_entity(user_model) if user_model else None

    def save(self, user: User) -> User:
        user_model = UserModel(
            id=str(user.id),
            email=str(user.email),
            hashed_password=user.hashed_password,
            name=user.name,
            created_at=user.created_at,
        )
        self.session.add(user_model)
        self.session.commit()
        self.session.refresh(user_model)
        return self._to_entity(user_model)

    @staticmethod
    def _to_entity(model: UserModel) -> User:
        return User(
            id=UUID(model.id),
            email=EmailAddress(model.email),
            hashed_password=model.hashed_password,
            name=model.name,
            created_at=model.created_at,
        )
