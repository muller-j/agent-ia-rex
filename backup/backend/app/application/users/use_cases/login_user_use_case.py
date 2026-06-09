from dataclasses import dataclass
from uuid import UUID

from app.domain.users.entities.email_address import EmailAddress
from app.domain.users.errors.invalid_credentials_exception import InvalidCredentialsException
from app.domain.users.mappers.user_to_token_claims_mapper import UserToTokenClaimsMapper
from app.domain.users.ports.password_hasher import PasswordHasher
from app.domain.users.ports.tokenizer import Tokenizer
from app.domain.users.ports.user_repository import UserRepository


@dataclass(frozen=True)
class LoginResponse:
    user_id: UUID
    access_token: str
    refresh_token: str


class LoginUserUseCase:

    def __init__(
        self,
        user_repository: UserRepository,
        password_hasher: PasswordHasher,
        tokenizer: Tokenizer,
    ):
        self.user_repository = user_repository
        self.password_hasher = password_hasher
        self.tokenizer = tokenizer

    def execute(self, email: str, plain_password: str) -> LoginResponse:
        email_address = EmailAddress(email)

        user = self.user_repository.find_by_email(email_address)

        if user is None:
            raise InvalidCredentialsException()

        if not self.password_hasher.verify(plain_password, user.hashed_password):
            raise InvalidCredentialsException()

        token_claims = UserToTokenClaimsMapper.to_token_claims(user)

        access_token = self.tokenizer.generate_access_token(token_claims)
        refresh_token = self.tokenizer.generate_refresh_token(token_claims)

        return LoginResponse(
            user_id=user.id,
            access_token=access_token,
            refresh_token=refresh_token,
        )
