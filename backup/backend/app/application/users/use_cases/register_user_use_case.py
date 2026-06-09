from dataclasses import dataclass
from uuid import UUID

from app.domain.users.entities.email_address import EmailAddress
from app.domain.users.entities.user import User
from app.domain.users.errors.user_already_exists_exception import UserAlreadyExistsException
from app.domain.users.ports.password_hasher import PasswordHasher
from app.domain.users.ports.user_repository import UserRepository


@dataclass(frozen=True)
class RegisterResponse:
    id: UUID
    email: str
    name: str


class RegisterUserUseCase:

    def __init__(
        self,
        user_repository: UserRepository,
        password_hasher: PasswordHasher,
    ):
        self.user_repository = user_repository
        self.password_hasher = password_hasher

    def execute(self, email: str, password: str, name: str) -> RegisterResponse:
        email_address = EmailAddress(email)

        existing_user = self.user_repository.find_by_email(email_address)
        if existing_user is not None:
            raise UserAlreadyExistsException()

        hashed_password = self.password_hasher.hash(password)

        user = User(
            email=email_address,
            hashed_password=hashed_password,
            name=name,
        )

        saved_user = self.user_repository.save(user)

        return RegisterResponse(
            id=saved_user.id,
            email=str(saved_user.email),
            name=saved_user.name,
        )
