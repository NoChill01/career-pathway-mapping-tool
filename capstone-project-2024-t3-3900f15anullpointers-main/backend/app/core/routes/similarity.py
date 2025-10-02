from sqlalchemy.sql import text
from db import get_session, get_engine
import models
from db import get_session
from utlis import get_json
from fastapi import APIRouter

############## Similarity  ENDPOINTS ###########

router = APIRouter()


############## GET  ENDPOINTS ###########

# retrievs all the similarity reports from the database
@router.get("/")
def get_all_job_similarity():

    session = get_session()

    similarity_reports = session.query(models.t_JOB_SIMILARITY_REPORTS).all()

    session.close()

    return get_json(similarity_reports)
