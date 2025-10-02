

import models
from db import get_session
from utlis import get_json
import schemas
from crud import *

from typing import Annotated

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.exc import DBAPIError

from fastapi import Depends

from sqlalchemy.orm import  Session



from fastapi import APIRouter, HTTPException, Depends

from copy import copy

from login_lib import verify_token

router = APIRouter()


############## GET ENDPOINTS ###########

@router.get("/")
def get_all_demand():
    session = get_session()
    try:
        # query the CURRENTDEMAND table to fetch all demand records
        statement = select(
            models.CURRENTDEMAND.CURR_DEMAND_ID.label('ID'),
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC.label('Name')
        )

        # Execute the query
        demands = session.execute(statement).fetchall()
        return get_json(demands)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving demands: {e}")
    finally:
        session.close()


@router.get("/{demand_id}")
def get_demand_by_id(demand_id: int):
    session = get_session()
    try:
        # query to fetch the demands details by ID
        statement = select(
            models.CURRENTDEMAND.CURR_DEMAND_ID.label('ID'),
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC.label('Name')
        ).where(models.CURRENTDEMAND.CURR_DEMAND_ID == demand_id)

        # Execute the query
        demand = session.execute(statement).first()
        return get_json(demand)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving demand by id: {e}")
    finally:
        session.close()




@router.get("/{id}")
def get_demand_by_id(id: int):
    session = get_session()
    try:

        currentDemand = session.query(models.CURRENTDEMAND).filter(
            models.CURRENTDEMAND.CURR_DEMAND_ID == id).all()

        session.close()

        return get_json(currentDemand)
    except DBAPIError as e:
        session.close()
        return get_json("fail")


############## POST ENDPOINTS ###########

# endpoint to create a new demand entry
@router.post("/", dependencies=[Depends(verify_token)])
def new_demand(demand: schemas.DemandBase):


    session = get_session()

    try:
        # create a new demand object
        new_demand = models.CURRENTDEMAND(
            CURRENT_DEMAND_DESC=demand.CURRENT_DEMAND_DESC
        )

        create_table_entry(new_demand, session)

        # retrieve the newly created demand
        new_demand_model = session.query(models.CURRENTDEMAND).filter(
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC == demand.CURRENT_DEMAND_DESC).first()

        return_obj = copy(new_demand_model)

        session.commit()
        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in creating demand: {e}")
    finally:
        session.close()


############# DELETE ENDPOINTS ###########

# endpoint to delete a demand entry by its ID
@router.delete("/{demand_id}" , dependencies=[Depends(verify_token)])
def delete_demand_on_id(demand_id: int):

    session = get_session()
    try:

        # check if the demand type is currently in use
        job_role_count = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_DEMAND_ID == demand_id).count()

        if job_role_count != 0:
            raise HTTPException(
                status_code=412, detail="Demand type attempting to delete is currently in use")

        # fetch and delete the demand entry
        demand_model = session.query(models.CURRENTDEMAND).filter(
            models.CURRENTDEMAND.CURR_DEMAND_ID == demand_id).first()

        return_obj = copy(demand_model)
        
        session.delete(demand_model)

        session.commit()

        return get_json(return_obj)

    finally:
        session.close()


############## Put ENDPOINTS ###########

@router.put("/{demand_id}", dependencies=[Depends(verify_token)])
def update_demand(demand_id: int, demand: schemas.DemandBase):

    session = get_session()

    try:
        # fetch the demand entry record to be updated
        demand_model = session.query(models.CURRENTDEMAND).get(demand_id)

        # update the entries attributes based on the request data
        for key, value in demand.dict().items():
            setattr(demand_model, key, value)

        return_obj = copy(demand_model)

        session.commit()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in editing demand: {e}")
    finally:
        session.close()
