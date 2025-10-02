import models
from db import get_session
from utlis import get_json
import schemas
from crud import *

from sqlalchemy import delete

from copy import copy

from fastapi import APIRouter, Depends, HTTPException

from login_lib import verify_token


router = APIRouter()

############## GET ENDPOINTS ###########

# retrieve all skills
@router.get("/")
def get_all_skills():
    session = get_session()
    try:
        statement = select(
            models.SKILL.SKILL_ID.label('ID'),
            models.SKILL.SKILL_NAME.label('Name'),
            models.SKILL.SKILL_DESC.label('Description'),
        )

        # Execute the query
        skills = session.execute(statement).fetchall()
        return get_json(skills)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving skills: {e}")
    finally:
        session.close()

# retrieve skill by id
@router.get("/{id}")
def get_skill_on_id(id: int):
    session = get_session()
    try:
        statement = select(
            models.SKILL.SKILL_ID.label('ID'),
            models.SKILL.SKILL_NAME.label('Name'),
            models.SKILL.SKILL_DESC.label('Description'),
        ).where(models.SKILL.SKILL_ID == id)

        # Execute the query
        skill = session.execute(statement).first()
        return get_json(skill)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving skill by id: {e}")
    finally:
        session.close()


############## Post ENDPOINTS ###########

# add a new skill to the database
@router.post("/", dependencies=[Depends(verify_token)])
def post_new_skill(skill: schemas.SkillBase):
    session = get_session()
    try:
        new_skill = models.SKILL(
            SKILL_NAME=skill.SKILL_NAME,
            SKILL_DESC=skill.SKILL_DESC
        )

        # save the new skill to the database
        create_table_entry(new_skill, session)

        # fetch the newly added skill
        new_skill_model = session.query(models.SKILL).filter(
            models.SKILL.SKILL_NAME == skill.SKILL_NAME).first()

        return_obj = copy(new_skill_model)

        session.commit()
        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in posting new skill: {e}")
    finally:
        session.close()


############## DELETE ENDPOINTS ###########

# delete a skill by id
@router.delete("/{skill_id}", dependencies=[Depends(verify_token)])
def delete_skill_on_id(skill_id: int):
    session = get_session()
    try:

        skill_model = session.query(models.SKILL).filter(
            models.SKILL.SKILL_ID == skill_id).first()

        return_obj = copy(skill_model)

        delete_statement = models.t_JOB_SKILL_MAPPING.delete().where(
            models.t_JOB_SKILL_MAPPING.c.SKILL_ID == skill_id)

        session.execute(delete_statement)

        session.delete(skill_model)

        session.commit()
        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in deleting skill: {e}")
    finally:
        session.close()


############## Put ENDPOINTS ###########

# update a skill by id
@router.put("/{skill_id}", dependencies=[Depends(verify_token)])
def update_skill(skill_id: int, skill: schemas.SkillBase):
    session = get_session()
    try:

        skill_model = session.query(models.SKILL).get(skill_id)

        for key, value in skill.dict().items():
            setattr(skill_model, key, value)

        return_obj = copy(skill_model)

        session.commit()
        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in updating skill: {e}")
    finally:
        session.close()
