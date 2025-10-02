# File will be used to setup classes/functions that will connect and execute queries to MySQL DB
# Classes in this file will be used in main.py

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from settings import HOST_MODE, DB_LOCAL_STRING, DB_DOCKER_STRING


from sqlalchemy.orm import Session


# Dev DBs

if HOST_MODE == 'local':
    engine = create_engine(DB_LOCAL_STRING)
elif HOST_MODE == 'docker':
    engine = create_engine(DB_DOCKER_STRING)


Session = sessionmaker(bind=engine)

# Get current session
def get_session():

    session = Session()
    return session

# Get connection
def get_conn():

    con = engine.connect()

    return con

# Get engine
def get_engine():

    return engine
