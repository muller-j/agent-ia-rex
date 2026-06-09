from fastapi import APIRouter, Depends, HTTPException, status

from app.application.users.use_cases.login_user_use_case import (
    LoginUserUseCase,
)
from app.application.users.use_cases.register_user_use_case import (
    RegisterUserUseCase,
)
from app.domain.users.errors.invalid_credentials_exception import (
    InvalidCredentialsException,
)
from app.domain.users.errors.user_already_exists_exception import (
    UserAlreadyExistsException,
)
from app.domain.users.entities.user import User
from app.infrastructure.api.dependencies import (
    get_current_user,
    get_password_hasher,
    get_tokenizer,
    get_user_repository,
)
from pydantic import BaseModel, EmailStr

router = APIRouter(prefix="/auth", tags=["auth"])


# --- Request / Response schemas ---

class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    email: str
    password: str
    name: str


class LoginResponse(BaseModel):
    user_id: str
    access_token: str
    refresh_token: str


class RegisterResponse(BaseModel):
    id: str
    email: str
    name: str


class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    created_at: str


# --- Routes ---

@router.post("/register", response_model=RegisterResponse, status_code=status.HTTP_201_CREATED)
def register(
    body: RegisterRequest,
    password_hasher=Depends(get_password_hasher),
    user_repository=Depends(get_user_repository),
):
    use_case = RegisterUserUseCase(
        user_repository=user_repository,
        password_hasher=password_hasher,
    )
    try:
        result = use_case.execute(
            email=body.email,
            password=body.password,
            name=body.name,
        )
        return RegisterResponse(
            id=str(result.id),
            email=result.email,
            name=result.name,
        )
    except UserAlreadyExistsException as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=e.message,
        )


@router.post("/login", response_model=LoginResponse)
def login(
    body: LoginRequest,
    password_hasher=Depends(get_password_hasher),
    tokenizer=Depends(get_tokenizer),
    user_repository=Depends(get_user_repository),
):
    use_case = LoginUserUseCase(
        user_repository=user_repository,
        password_hasher=password_hasher,
        tokenizer=tokenizer,
    )
    try:
        result = use_case.execute(email=body.email, plain_password=body.password)
        return LoginResponse(
            user_id=str(result.user_id),
            access_token=result.access_token,
            refresh_token=result.refresh_token,
        )
    except InvalidCredentialsException as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=e.message,
        )


@router.get("/me", response_model=UserResponse)
def me(current_user: User = Depends(get_current_user)):
    return UserResponse(
        id=str(current_user.id),
        email=str(current_user.email),
        name=current_user.name,
        created_at=current_user.created_at.isoformat(),
    )
