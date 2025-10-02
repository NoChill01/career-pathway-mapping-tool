import models
from db import get_session
from utlis import get_json
import schemas
from crud import *

from fastapi import APIRouter, HTTPException, Depends

from copy import copy

from login_lib import verify_token


router = APIRouter()


############## GET ENDPOINTS ###########

# retrieve all job types
@router.get("/")
def get_all_job_types():
    session = get_session()
    try:
        statement = select(
            models.JOBTYPE.JOB_TYPE_ID.label('ID'),
            models.JOBTYPE.JOB_TYPE_DESC.label('Name')
        )

        # Execute the query and fetch results
        job_types = session.execute(statement).fetchall()
        return get_json(job_types)
    except Exception as e:
        # rollback the session in case of error
        session.rollback()
        raise HTTPException(400, f"Error in retrieving Job Types: {e}")
    finally:
        session.close()

# retrieve job type by id
@router.get("/{jobtype_id}")
def get_jobtype_by_id(jobtype_id: int):
    session = get_session()
    try:
        statement = select(
            models.JOBTYPE.JOB_TYPE_ID.label('ID'),
            models.JOBTYPE.JOB_TYPE_DESC.label('Name')
        ).where(models.JOBTYPE.JOB_TYPE_ID == jobtype_id)

        # Execute the query and fetch the result
        job_type = session.execute(statement).first()
        return get_json(job_type)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving Job Type by id: {e}")
    finally:
        session.close()


############## POST ENDPOINTS ###########

# add new job type
@router.post("/", dependencies=[Depends(verify_token)])
def new_jobtype(jobtype: schemas.JobtypeBase):
    session = get_session()
    try:
        
        # create a new job type object
        new_jobtype = models.JOBTYPE(
            JOB_TYPE_DESC=jobtype.JOB_TYPE_DESC
        )

        # add the new job type to the database
        create_table_entry(new_jobtype, session)

        # retrieve the newly added job type
        new_jobtype_model = session.query(models.JOBTYPE).filter(
            models.JOBTYPE.JOB_TYPE_DESC == jobtype.JOB_TYPE_DESC).first()

        return_obj = copy(new_jobtype_model)

        session.commit()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in adding new Job Type: {e}")
    finally:
        session.close()


############# DELETE ENDPOINTS ###########

# delete job type by id
@router.delete("/{jobtype_id}" , dependencies=[Depends(verify_token)])
def delete_jobtype_on_id(jobtype_id: int):
    session = get_session()
    try:

        # check if the job type is currently in use
        job_role_count = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_TYPE_ID == jobtype_id).count()

        # if the job type is in use then raise an error
        if job_role_count != 0:
            raise HTTPException(
                status_code=412, detail="Job type attempting to delete is currently in use")

        # retrieve the job type to be deleted
        job_type_model = session.query(models.JOBTYPE).filter(
            models.JOBTYPE.JOB_TYPE_ID == jobtype_id).first()

        return_obj = copy(job_type_model)

        session.delete(job_type_model)

        session.commit()

        return get_json(return_obj)
    finally:
        session.close()


############## Put ENDPOINTS ###########

# update job type
@router.put("/{jobtype_id}", dependencies=[Depends(verify_token)])
def update_jobtype(jobtype_id: int, jobtype: schemas.JobtypeBase):
    session = get_session()
    try:

        # retrieve the job type to be updated
        jobtype_model = session.query(models.JOBTYPE).get(jobtype_id)

        # update the job type object
        for key, value in jobtype.dict().items():
            setattr(jobtype_model, key, value)

        # return the updated job type
        return_obj = copy(jobtype_model)

        session.commit()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in editing Job Type: {e}")
    finally:
        session.close()
