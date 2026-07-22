from typing import Annotated
from fastapi import APIRouter, HTTPException, Path
from schemas import UserCreate, UserResponse, MessageResponse

router = APIRouter()

users = [
    {"id": 1, "name": "Fedya", "address": "Fergana", "phone": "+44"},
    {"id": 2, "name": "Jalil", "address": "Tashkent", "phone": "+77"},
    {"id": 3, "name": "Toxir", "address": "Andijan", "phone": "+99"},
    {"id": 4, "name": "Otabek", "address": "Namangan", "phone": "+55"},
    {"id": 5, "name": "Maruf", "address": "Samarqand", "phone": "+66"},
]


@router.get("/users/")
def all_users() -> list[UserResponse]:
    return [UserResponse(**user) for user in users]


@router.get("/users/{user_id}")
def get_user(user_id: Annotated[int, Path(ge=1, le=6)]) -> UserResponse | HTTPException:
    for user in users:
        if user.get("id") == user_id:
            return UserResponse(**user)

    return HTTPException(detail="Bunday idda user yo'q", status_code=404)


@router.get("/users/address/{address}")
def get_address(address: str) -> UserResponse | HTTPException:
    for user in users:
        if user.get("address") == address:
            return UserResponse(**user)

    return HTTPException(detail="Bunday manzilda user yo'q", status_code=404)

@router.post("/users/")
def create_user(user: UserCreate) -> MessageResponse:
    users.append(
        {
            "id": len(users) + 1,
            "name": user.name,
            "address": user.address,
            "phone": user.phone,
        }
    )
    return MessageResponse(message="User create successful")