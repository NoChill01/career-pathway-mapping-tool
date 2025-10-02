
from typing import Annotated
import jwt

from passlib.context import CryptContext
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends, HTTPException, FastAPI, Header, Security
from datetime import datetime, timedelta
from fastapi.security import APIKeyHeader


app = FastAPI()

api_key_header = APIKeyHeader(name="Authorization", auto_error=False)

SECRET_KEY = "aee72f040b58e23ef57e77ab3360e64ef7b4fab17f09b8c6c244ac6fd245eea5"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password Hasher
context = CryptContext(schemes=['bcrypt'], deprecated='auto')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

admin_db = {
    "admin": {
        "username": "admin",
        "hashed_password": context.hash("securepassword")
    }
}


def password_verification(plain_string, hashed_string):
    return context.verify(plain_string, hashed_string)


# Token with attributes for actual token key and type
class Token(BaseModel):
    token: str
    token_type: str


# Token contents after decoding contains the username
class TokenData(BaseModel):
    username: str

# Models for user
class User(BaseModel):
    username: str
    hashed_password: str

# Gets user based on their username from the db
def get_user_in_db(username: str):
    if username in admin_db:
        return User(**(admin_db.get(username)))

# Generates a JWT token for the frontend to store
def generate_token(user_info: dict):
    info_copy = user_info.copy()
    expiry_time = datetime.now() + timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
    info_copy.update({"exp": expiry_time})
    encoded_jwt = jwt.encode(info_copy, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# Authenticates the user based on their username and password
def authenticate_user(username: str, password: str):
    user = get_user_in_db(username)
    if not user:
        return None
    if password_verification(password, user.hashed_password):
        return user
    return None

# Authenticates the user and sens the token
def login_token_generate(form_data):
    user = authenticate_user(form_data.username, form_data.password)
    if get_logged_in_user(form_data.token):
        raise HTTPException(
            status_code=401, detail="Token already issued"
        )
    if not user:
        raise HTTPException(
            status_code=400, detail="Incorrect email or password"
        )
    return {
        "token": generate_token(admin_db.get(form_data.username)),
    }

# Gets the user based on the token
@app.get("/users")
def get_logged_in_user(token: str):
    invalid_credential_exception = HTTPException(
        status_code=401, detail="Could not validate")
    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = data["username"]
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401, detail="Token expired"
        )
    except jwt.PyJWTError:
        return None
    user = get_user_in_db(username)
    if not user:
        raise None
    return user.username

# Verifies the token sent from the frontend
def verify_token(authorization: str = Security(api_key_header)):

    token = authorization


    if (not get_logged_in_user(token)):
        raise HTTPException(status_code=401, detail="Unauthorized")
    
    return token


api_key_header = APIKeyHeader(name="Authorization", auto_error=False)
