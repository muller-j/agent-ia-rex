class InvalidCredentialsException(Exception):
    def __init__(self, message: str = "Email ou mot de passe incorrect."):
        self.message = message
        super().__init__(self.message)
