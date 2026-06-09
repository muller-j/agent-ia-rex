from app.domain.users.entities.user import User


class UserToTokenClaimsMapper:

    @staticmethod
    def to_token_claims(user: User) -> dict:
        return {
            "sub": str(user.id),
            "email": str(user.email),
            "name": user.name,
        }
