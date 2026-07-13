from sqlalchemy.orm import Session
from app import models, schemas


# Get User by Email
def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


# Get User by Phone
def get_user_by_phone(db: Session, phone: str):
    return db.query(models.User).filter(models.User.phone == phone).first()


# Create User
def create_user(db: Session, user: schemas.UserCreate, hashed_password: str):
    new_user = models.User(
        name=user.name,
        email=user.email,
        phone=user.phone,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# Get All Users
def get_all_users(db: Session):
    return db.query(models.User).all()