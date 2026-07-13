from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas, crud
from app.utils import hash_password, verify_password

router = APIRouter()


@router.post("/signup", response_model=schemas.UserResponse)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):

    # Check Email
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # Check Phone
    if crud.get_user_by_phone(db, user.phone):
        raise HTTPException(
            status_code=400,
            detail="Phone number already exists"
        )

    # Hash Password
    hashed_password = hash_password(user.password)

    # Save User
    return crud.create_user(db, user, hashed_password)


@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):

    # Find user by email
    db_user = crud.get_user_by_email(db, user.email)

    if not db_user:
        raise HTTPException(
            status_code=400,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=400,
            detail="Invalid email or password"
        )

    return {"message": "Login Successful", "user": db_user.name}