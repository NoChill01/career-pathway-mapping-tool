

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from sqlalchemy import text

from typing import Generator
import pytest

from app.core.main import app
from app.core.db import *



def db_reinitialise():

    with open("SQL Scripts/initialise_db.sql", "r") as file:
        sql_commands = file.read()

    with engine.connect() as connection:
        for statement in sql_commands.split(";"):
            if statement.strip():
                connection.execute(text(statement))


@pytest.fixture(scope="function", autouse=True)
def setup_test_database():

    db_reinitialise()  

    yield


    db_reinitialise()


# non-login client
@pytest.fixture(scope="function")
def explorer_client() -> Generator[TestClient, None, None]:

    yield TestClient(app)


# logged in client (admin)
@pytest.fixture(scope="function")
def admin_client() -> Generator[TestClient, None, None]:

    client = TestClient(app)

    response = client.post("/api/login/", json={"username": "admin", "password": "securepassword", 'token': ""})

    token = response.json()["token"]

    client.headers = {"Authorization": token}

    yield client


