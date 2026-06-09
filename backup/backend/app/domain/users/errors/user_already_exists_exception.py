class UserAlreadyExistsException(Exception):
    def __init__(self, message: str = "Un utilisateur avec cet email existe déjà."):
        self.message = message
        super().__init__(self.message)
