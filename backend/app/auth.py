from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import schemas, crud
from app.utils import hash_password, verify_password
from app.security import create_access_token, verify_token
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import timedelta

security = HTTPBearer()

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

    # Generate JWT Token
    access_token = create_access_token(data={"sub": db_user.email})

    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "user_name": db_user.name
    }


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security), db: Session = Depends(get_db)):
    token = credentials.credentials
    payload = verify_token(token)
    if payload is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    email = payload.get("sub")
    if email is None:
        raise HTTPException(status_code=401, detail="Invalid token")
    user = crud.get_user_by_email(db, email=email)
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return user


@router.get("/profile", response_model=schemas.UserResponse)
def get_profile(current_user=Depends(get_current_user)):
    return current_user


@router.post("/forgot-password")
def forgot_password(request: schemas.ForgotPasswordRequest, db: Session = Depends(get_db)):
    user = crud.get_user_by_email(db, request.email)
    if not user:
        # Prevent email enumeration by returning success anyway, but for demo we can error
        raise HTTPException(status_code=404, detail="User not found")
    
    # In a real app, you would send an email with a reset link.
    # For demo, we just generate a short-lived token and return it directly.
    reset_token = create_access_token(data={"sub": user.email, "type": "reset"}, expires_delta=timedelta(minutes=15))
    
    return {"message": "Reset email sent (Mocked for demo)", "reset_token": reset_token}


@router.post("/reset-password")
def reset_password(request: schemas.ResetPasswordRequest, db: Session = Depends(get_db)):
    payload = verify_token(request.token)
    if payload is None or payload.get("type") != "reset":
        raise HTTPException(status_code=400, detail="Invalid or expired reset token")
    
    email = payload.get("sub")
    user = crud.get_user_by_email(db, email)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    hashed_password = hash_password(request.new_password)
    user.password = hashed_password
    db.commit()
    
    return {"message": "Password updated successfully"}