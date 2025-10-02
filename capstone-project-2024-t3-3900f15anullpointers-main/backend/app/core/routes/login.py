from fastapi import APIRouter, Body, HTTPException

import models

from login_lib import login_token_generate

router = APIRouter()

# authenticates a user and generates a login token
@router.post("/")
def login(login: models.LOGIN = Body(..., example={
    "username": "admin",
    "password": "securepassword",
    "token": ""
})):
    try:
        # generate a token for the given login credentials
        result = login_token_generate(login)
        print(result)
        return result
    except HTTPException as e:
        raise HTTPException(400, f"Unsuccessful: {e}")
