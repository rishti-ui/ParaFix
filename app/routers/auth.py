from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.utils.hashing import hash_password 
from app.model import User
from app.schemas import UserCreate, UserResponse


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register", response_model=UserResponse,status_code=201)
def create_user(create_user_request: UserCreate, db: Session = Depends(get_db)):

    if db.query(User).filter(User.email == create_user_request.email).first() :
        raise HTTPException(status_code=409, detail="This email has already been registered")

    if create_user_request.phone is not None:
        if db.query(User).filter(User.phone == create_user_request.phone).first() :
                raise HTTPException(status_code=409, detail="This phone number has already been registered")


    create_user_model = User(
        full_name=create_user_request.full_name,
        email=create_user_request.email,
        phone=create_user_request.phone,
        password_hash=hash_password(create_user_request.password)
    )

    db.add(create_user_model)
    db.commit()
    db.refresh(create_user_model)

    return create_user_model

    