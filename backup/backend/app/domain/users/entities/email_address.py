import re
from dataclasses import dataclass


@dataclass(frozen=True)
class EmailAddress:
    value: str

    _EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

    def __post_init__(self) -> None:
        if not self._EMAIL_PATTERN.match(self.value):
            raise ValueError(f"L'adresse email '{self.value}' n'est pas valide.")

    def __str__(self) -> str:
        return self.value
