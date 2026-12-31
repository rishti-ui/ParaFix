from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.utils.hashing import hash_password,verify_password
from app.model import User
from app.schemas import UserCreate, UserResponse
from app.utils.jwt import create_access_token
from app.schemas import UserLogin, Token
from app.utils.authentication import get_current_user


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

@router.post("/login", response_model=Token)
def login_user(login_request: UserLogin , db : Session = Depends(get_db)):
     
     #Find User
     user= db.query(User).filter(User.email == login_request.email).first()

     #check if user exists
     if not user :
          raise HTTPException(status_code=401, detail="Invalid Email or Password")
     #verify password
     if not verify_password(login_request.password , user.password_hash):
          raise HTTPException(status_code=401 , detail="Invalid Email or Password")

     if user.account_status != "active":
          raise HTTPException(status_code=403 , detail="Your Account is Suspended")

     access_token = create_access_token(
          data= {"sub": str(user.user_id)}
     )

     return {"access_token": access_token , "token_type": "bearer"} 


@router.get("/me", response_model=UserResponse)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user
    