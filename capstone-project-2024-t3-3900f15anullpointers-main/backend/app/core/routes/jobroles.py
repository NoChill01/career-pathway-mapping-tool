import models
from .similarityHelpers import *
from db import get_session, get_engine
from sqlalchemy.orm import Session
from utlis import get_json
import schemas
from typing import List
from crud import *
import json


from sqlalchemy.sql import text
from sqlalchemy.exc import DBAPIError, SQLAlchemyError

from sqlalchemy.sql import text

from fastapi import APIRouter, Depends, HTTPException

from copy import copy

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
from login_lib import verify_token

import threading
import queue

router = APIRouter()

task_queue = queue.Queue()
queue_lock = threading.Lock()


############## GET  ENDPOINTS ###########

# retrieve all job roles
@router.get("/")
def get_complete_job_by_id():

    # get all job roles
    session = get_session()
    try:
        job_roles = session.query(models.JOBROLE).all()
        return get_json(job_roles)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving job roles: {e}")
    finally:
        session.close()

# retrieve job role by id
@router.get("/view/{approved_status}")
def get_filled_jobrole_table(approved_status: bool):

    # get all job roles
    session = get_session()
    try:
        
        # create aliases for models to simplify joins:
        # alias for transition roles
        jr_2 = aliased(models.JOBROLE)
        # alias for similar job roles
        jr_3 = aliased(models.JOBROLE)

        statement = select(
            models.JOBROLE.JOB_ID.label('ID'),
            models.JOBROLE.JOB_TITLE.label('Job_Title'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Sectors'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Sub_Sectors'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | ')) - 3), ' | ,', ' | ').label('Job_Family'),
            func.replace(func.substr(func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | ')) - 3), ' | ,', ' | ').label('Functional_Areas'),
            models.JOBROLE.JOB_KEYWORDS.label('Keywords'),
            models.JOBTYPE.JOB_TYPE_DESC.label('Job_Type'),
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC.label('Demand_Status'),
            models.JOBROLE.JOB_DESC.label('Job_Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SKILL.SKILL_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SKILL.SKILL_NAME), ' | ')) - 3), ' | ,', ' | ').label('Skills_And_Competencies'),
            models.JOBROLE.RELATED_TECH_TOOL.label(
                'Related_Technologies_And_Tools'),
            models.JOBROLE.POTENTIAL_TRANSITION_ROLES.label(
                'Potential_Transition_Roles'),
            func.replace(func.substr(func.group_concat(func.distinct(jr_2.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(jr_2.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Potential_Transition_Roles_LINK'),
            models.JOBROLE.REQUIRED_RESKILL_UPSKILL.label(
                'Reskilling_Upskilling'),
            models.JOBROLE.APPROVAL_STATUS.label('Approval_Status'),
            func.concat(func.round(models.JOBROLE.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.JOBROLE.MOST_SIMILAR_JOB.label('MOST_SIMILAR_JOB'),
            jr_3.JOB_TITLE.label('MOST_SIMILAR_JOB_TITLE'),
        ).select_from(models.JOBROLE).\
            outerjoin(models.t_SECTOR_JOB_MAPPING, models.t_SECTOR_JOB_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SECTOR, models.SECTOR.SECTOR_ID == models.t_SECTOR_JOB_MAPPING.c.SECTOR_ID).\
            outerjoin(models.t_SUBSECTOR_JOB_MAPPING, models.t_SUBSECTOR_JOB_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_ID == models.t_SUBSECTOR_JOB_MAPPING.c.SUBSECTOR_ID).\
            outerjoin(models.t_JOB_FAM_JOB_ROLE_MAPPING, models.t_JOB_FAM_JOB_ROLE_MAPPING.c.JOB_NAME_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_ID == models.t_JOB_FAM_JOB_ROLE_MAPPING.c.FAMILY_ID).\
            outerjoin(models.t_JOB_FUNC_JOB_ROLE_MAPPING, models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.FUNC_ID).\
            outerjoin(models.JOBTYPE, models.JOBTYPE.JOB_TYPE_ID == models.JOBROLE.JOB_TYPE_ID).\
            outerjoin(models.CURRENTDEMAND, models.CURRENTDEMAND.CURR_DEMAND_ID == models.JOBROLE.JOB_DEMAND_ID).\
            outerjoin(models.t_JOB_SKILL_MAPPING, models.t_JOB_SKILL_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SKILL, models.SKILL.SKILL_ID == models.t_JOB_SKILL_MAPPING.c.SKILL_ID).\
            outerjoin(models.t_TRANSITION_ROLES, models.t_TRANSITION_ROLES.c.FROM_JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(jr_2, jr_2.JOB_ID == models.t_TRANSITION_ROLES.c.TO_JOB_ID).\
            outerjoin(jr_3, jr_3.JOB_ID == models.JOBROLE.MOST_SIMILAR_JOB).\
            where(models.JOBROLE.APPROVAL_STATUS == approved_status).\
            group_by(models.JOBROLE.JOB_ID).\
            order_by(models.JOBROLE.JOB_TITLE)

        result = session.execute(statement).fetchall()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in retrieving job roles by approval status: {e}")
    finally:
        session.close()

# retrieve job role by id
@router.get("/view/id/{job_id}")
def get_jobrole_by_id(job_id: int):

    session = get_session()
    try:

        jr_2 = aliased(models.JOBROLE)
        jr_3 = aliased(models.JOBROLE)

        statement = select(
            models.JOBROLE.JOB_ID.label('ID'),
            models.JOBROLE.JOB_TITLE.label('Job_Title'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Sectors'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Sub_Sectors'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | ')) - 3), ' | ,', ' | ').label('Job_Family'),
            func.replace(func.substr(func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | ')) - 3), ' | ,', ' | ').label('Functional_Areas'),
            models.JOBROLE.JOB_KEYWORDS.label('Keywords'),
            models.JOBTYPE.JOB_TYPE_DESC.label('Job_Type'),
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC.label('Demand_Status'),
            models.JOBROLE.JOB_DESC.label('Job_Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SKILL.SKILL_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SKILL.SKILL_NAME), ' | ')) - 3), ' | ,', ' | ').label('Skills_And_Competencies'),
            models.JOBROLE.RELATED_TECH_TOOL.label(
                'Related_Technologies_And_Tools'),
            models.JOBROLE.POTENTIAL_TRANSITION_ROLES.label(
                'Potential_Transition_Roles'),
            func.replace(func.substr(func.group_concat(func.distinct(jr_2.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(jr_2.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Potential_Transition_Roles_LINK'),
            models.JOBROLE.REQUIRED_RESKILL_UPSKILL.label(
                'Reskilling_Upskilling'),
            models.JOBROLE.APPROVAL_STATUS.label('Approval_Status'),
            func.concat(func.round(models.JOBROLE.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.JOBROLE.MOST_SIMILAR_JOB.label('MOST_SIMILAR_JOB'),
            jr_3.JOB_TITLE.label('MOST_SIMILAR_JOB_TITLE'),
        ).select_from(models.JOBROLE).\
            outerjoin(models.t_SECTOR_JOB_MAPPING, models.t_SECTOR_JOB_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SECTOR, models.SECTOR.SECTOR_ID == models.t_SECTOR_JOB_MAPPING.c.SECTOR_ID).\
            outerjoin(models.t_SUBSECTOR_JOB_MAPPING, models.t_SUBSECTOR_JOB_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_ID == models.t_SUBSECTOR_JOB_MAPPING.c.SUBSECTOR_ID).\
            outerjoin(models.t_JOB_FAM_JOB_ROLE_MAPPING, models.t_JOB_FAM_JOB_ROLE_MAPPING.c.JOB_NAME_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_ID == models.t_JOB_FAM_JOB_ROLE_MAPPING.c.FAMILY_ID).\
            outerjoin(models.t_JOB_FUNC_JOB_ROLE_MAPPING, models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.FUNC_ID).\
            outerjoin(models.JOBTYPE, models.JOBTYPE.JOB_TYPE_ID == models.JOBROLE.JOB_TYPE_ID).\
            outerjoin(models.CURRENTDEMAND, models.CURRENTDEMAND.CURR_DEMAND_ID == models.JOBROLE.JOB_DEMAND_ID).\
            outerjoin(models.t_JOB_SKILL_MAPPING, models.t_JOB_SKILL_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SKILL, models.SKILL.SKILL_ID == models.t_JOB_SKILL_MAPPING.c.SKILL_ID).\
            outerjoin(models.t_TRANSITION_ROLES, models.t_TRANSITION_ROLES.c.FROM_JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(jr_2, jr_2.JOB_ID == models.t_TRANSITION_ROLES.c.TO_JOB_ID).\
            outerjoin(jr_3, jr_3.JOB_ID == models.JOBROLE.MOST_SIMILAR_JOB).\
            where(models.JOBROLE.JOB_ID == job_id).\
            group_by(models.JOBROLE.JOB_ID).\
            order_by(models.JOBROLE.JOB_TITLE)

        result = session.execute(statement).first()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving job roles by id: {e}")

    finally:
        session.close()


# retrieve job role by id
@router.get("/view")
def get_all_filled_jobrole_table():

    session = get_session()
    try:

        jr_2 = aliased(models.JOBROLE)
        jr_3 = aliased(models.JOBROLE)

        statement = select(
            models.JOBROLE.JOB_ID.label('ID'),
            models.JOBROLE.JOB_TITLE.label('Job_Title'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Sectors'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Sub_Sectors'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | ')) - 3), ' | ,', ' | ').label('Job_Family'),
            func.replace(func.substr(func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | ')) - 3), ' | ,', ' | ').label('Functional_Areas'),
            models.JOBROLE.JOB_KEYWORDS.label('Keywords'),
            models.JOBTYPE.JOB_TYPE_DESC.label('Job_Type'),
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC.label('Demand_Status'),
            models.JOBROLE.JOB_DESC.label('Job_Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SKILL.SKILL_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SKILL.SKILL_NAME), ' | ')) - 3), ' | ,', ' | ').label('Skills_And_Competencies'),
            models.JOBROLE.RELATED_TECH_TOOL.label(
                'Related_Technologies_And_Tools'),
            models.JOBROLE.POTENTIAL_TRANSITION_ROLES.label(
                'Potential_Transition_Roles'),
            func.replace(func.substr(func.group_concat(func.distinct(jr_2.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(jr_2.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Potential_Transition_Roles_LINK'),
            models.JOBROLE.REQUIRED_RESKILL_UPSKILL.label(
                'Reskilling_Upskilling'),
            models.JOBROLE.APPROVAL_STATUS.label('Approval_Status'),
            func.concat(func.round(models.JOBROLE.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.JOBROLE.MOST_SIMILAR_JOB.label('MOST_SIMILAR_JOB'),
            jr_3.JOB_TITLE.label('MOST_SIMILAR_JOB_TITLE'),
        ).select_from(models.JOBROLE).\
            outerjoin(models.t_SECTOR_JOB_MAPPING, models.t_SECTOR_JOB_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SECTOR, models.SECTOR.SECTOR_ID == models.t_SECTOR_JOB_MAPPING.c.SECTOR_ID).\
            outerjoin(models.t_SUBSECTOR_JOB_MAPPING, models.t_SUBSECTOR_JOB_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_ID == models.t_SUBSECTOR_JOB_MAPPING.c.SUBSECTOR_ID).\
            outerjoin(models.t_JOB_FAM_JOB_ROLE_MAPPING, models.t_JOB_FAM_JOB_ROLE_MAPPING.c.JOB_NAME_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_ID == models.t_JOB_FAM_JOB_ROLE_MAPPING.c.FAMILY_ID).\
            outerjoin(models.t_JOB_FUNC_JOB_ROLE_MAPPING, models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.FUNC_ID).\
            outerjoin(models.JOBTYPE, models.JOBTYPE.JOB_TYPE_ID == models.JOBROLE.JOB_TYPE_ID).\
            outerjoin(models.CURRENTDEMAND, models.CURRENTDEMAND.CURR_DEMAND_ID == models.JOBROLE.JOB_DEMAND_ID).\
            outerjoin(models.t_JOB_SKILL_MAPPING, models.t_JOB_SKILL_MAPPING.c.JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(models.SKILL, models.SKILL.SKILL_ID == models.t_JOB_SKILL_MAPPING.c.SKILL_ID).\
            outerjoin(models.t_TRANSITION_ROLES, models.t_TRANSITION_ROLES.c.FROM_JOB_ID == models.JOBROLE.JOB_ID).\
            outerjoin(jr_2, jr_2.JOB_ID == models.t_TRANSITION_ROLES.c.TO_JOB_ID).\
            outerjoin(jr_3, jr_3.JOB_ID == models.JOBROLE.MOST_SIMILAR_JOB).\
            group_by(models.JOBROLE.JOB_ID).\
            order_by(models.JOBROLE.JOB_TITLE)

        result = session.execute(statement).fetchall()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving job roles view: {e}")
    finally:
        session.close()

def refresh_similarity_in_db_impl(all_jobs, session):
    try:
        for job in all_jobs:
            update_job_similarity_score_db(job['ID'], session)
        return get_json("success")
    except Exception as e:
        raise HTTPException(400, f"Error in refreshing similarity scores: {e}")

# update all job role similarity scores
@router.get("/update_all_similarity_reports")
def update_all_job_role_similarity():
    session = get_session()
    try:
        response = get_all_filled_jobrole_table()
        all_jobs = json.loads(str(response.body.decode("utf-8")))

        for job1_index in range(len(all_jobs)):
            for job2_index in range(len(all_jobs)):
                if job1_index <= job2_index:
                    continue
                similarity_score = get_similarity(
                    all_jobs[job1_index], all_jobs[job2_index], getJobWeights())
                job1_id = all_jobs[job1_index]['ID']
                job2_id = all_jobs[job2_index]['ID']
                add_job_similarity_report(
                    job1_id, job2_id, similarity_score["similarity"], session)
                print(job1_index, ' < spacy + sklearn + nltk> ', job2_index, ': ',
                      round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_jobs, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating all job similarity scores: {e}")
    finally:
        session.close()


def task_worker():
    while True:
        task = task_queue.get()
        if task is None:
            break
        try:
            task_type, task_data = task["type"], task["data"]
            if task_type == "POST":
                post_new_jobrole_impl(**task_data)
            elif task_type == "DELETE":
                delete_job_role_on_id_impl(**task_data)
            elif task_type == "EDIT":
                update_job_role_impl(**task_data)
            elif task_type == "SIMILARITY":
                update_similarity_impl(**task_data)
            elif task_type == "REFRESH":
                print('refreshing state now')
                refresh_similarity_in_db_impl(**task_data)
            elif task_type == "PENDING":
                print('pending state now')
                update_pending_job_role_similarity_impl()
        except Exception as e:
            print(f"Error processing task {task_type}: {e}")
        finally:
            task_queue.task_done()


worker_thread = threading.Thread(target=task_worker, daemon=True)
worker_thread.start()


def enqueue_task(task_type, task_data):
    with queue_lock:
        task_queue.put({"type": task_type, "data": task_data})

# adds a new job role to the database. this task is added to the task queue for asynchronous processing
@router.post("/", dependencies=[Depends(verify_token)])
def post_new_jobrole(jobrole: schemas.JobRoleBase, webscraped: bool = False):
    enqueue_task("POST", {"jobrole": jobrole, "webscraped": webscraped})
    return {"status": "queued", "message": "Job role posting task added to queue"}

# deletes a job role from the database. this task is added to the task queue for asynchronous processing
@router.delete("/{job_id}", dependencies=[Depends(verify_token)])
def delete_job_role_on_id(job_id: int, edited: bool = False):
    session = get_session()
    try:
        job_name = get_job_name_by_id(job_id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retreiving job name: {e}")
    finally:
        session.close()

    enqueue_task("DELETE", {"job_name": job_name, "edited": edited})
    return {"status": "queued", "message": "Job role deletion task added to queue"}

# updates a job role in the database. this task is added to the task queue for asynchronous processing
@router.put("/{id}", dependencies=[Depends(verify_token)])
def update_job_role(id: int, job: schemas.JobRoleBase):
    session = get_session()
    try:
        job_name = get_job_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retreiving job name: {e}")
    finally:
        session.close()

    exists = job_exists(job_name)
    if exists > 0:
        enqueue_task("EDIT", {"job_name": job_name, "job": job})
        return {"status": "queued", "message": "Job role update task added to queue"}
    raise HTTPException(400, f"Job role with id {id} does not exist")

# updates the similarity scores for a specific job role by its ID
@ router.get("/update_one_similarity_reports/{job_id}")
def update_one_job_role_similarity(job_id: int, refresh: bool = True):
    enqueue_task("SIMILARITY", {"job_id": job_id, "refresh": refresh})
    return {"status": "queued", "message": "Job role similarity task added to queue"}


def refresh_similarity_in_db(all_jobs, session):
    enqueue_task("REFRESH", {"all_jobs": all_jobs, "session": session})
    return {"status": "queued", "message": "Job role refresh task added to queue"}


def update_pending_job_role_similarity():
    enqueue_task("PENDING", {})
    return {"status": "queued", "message": "Pending Job role refresh task added to queue"}


@ router.get("/update_one_similarity_reports/{job_id}")
def update_similarity_impl(job_id: int, refresh: bool = True):
    session = get_session()
    try:
        response1 = get_jobrole_by_id(job_id)
        to_check_job = json.loads(str(response1.body.decode("utf-8")))

        to_check_id = job_id

        all_jobs_response = get_all_filled_jobrole_table()
        all_jobs = json.loads(str(all_jobs_response.body.decode("utf-8")))

        for job1_index in range(len(all_jobs)):
            job1_id = all_jobs[job1_index]['ID']
            if job1_id == to_check_id:
                continue

            similarity_score = get_similarity(
                all_jobs[job1_index], to_check_job, getJobWeights())
            add_job_similarity_report(
                job1_id, to_check_id, similarity_score["similarity"], session)
            print(job1_id, ' <-> ', to_check_id, ': ',
                  round(similarity_score["similarity"]*100, 3), '%')

        if refresh:
            refresh_similarity_in_db(all_jobs, session)

        session.commit()
        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating one job similarity score: {e}")
    finally:
        session.close()


@router.get("/update_pending_similarity_reports")
def update_pending_job_role_similarity_impl():
    session = get_session()
    try:
        response1 = get_filled_jobrole_table(False)
        all_pending_jobs = json.loads(str(response1.body.decode("utf-8")))

        for job in all_pending_jobs:
            update_one_job_role_similarity(job['ID'], False)

        all_jobs_object = get_all_filled_jobrole_table()
        all_jobs = json.loads(str(all_jobs_object.body.decode("utf-8")))
        refresh_similarity_in_db(all_jobs, session)

        session.commit()
        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating pending job similarity scores: {e}")
    finally:
        session.close()

############## POST ENDPOINTS ###########

# implements the logic for adding a new job role to the database. also handles mapping 
# relationships with sectors, functional areas, skills, etc.
def post_new_jobrole_impl(jobrole: schemas.JobRoleBase, webscraped: bool = False):
    session = get_session()
    try:

        type_id = session.query(models.JOBTYPE).filter(
            models.JOBTYPE.JOB_TYPE_DESC == jobrole.JOB_TYPE).first().JOB_TYPE_ID

        demand_id = session.query(models.CURRENTDEMAND).filter(
            models.CURRENTDEMAND.CURRENT_DEMAND_DESC == jobrole.JOB_DEMAND).first().CURR_DEMAND_ID

        # Create new job role
        new_jobrole = models.JOBROLE(
            JOB_TITLE=jobrole.JOB_TITLE,
            JOB_KEYWORDS=jobrole.JOB_KEYWORDS,
            JOB_TYPE_ID=type_id,
            JOB_DEMAND_ID=demand_id,
            JOB_DESC=jobrole.JOB_DESC,
            RELATED_TECH_TOOL=jobrole.RELATED_TECH_TOOLS,
            POTENTIAL_TRANSITION_ROLES=jobrole.POTENTIAL_TRANSITION_ROLES,
            REQUIRED_RESKILL_UPSKILL=jobrole.REQUIRED_RESKILL_UPSKILL,
            APPROVAL_STATUS=jobrole.APPROVAL_STATUS
        )

        create_table_entry(new_jobrole, session)

        # Get id of new job
        new_job_model = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_TITLE == jobrole.JOB_TITLE).first()

        # sector  models
        sector_models = get_table_models_filter_col(
            models.SECTOR, models.SECTOR.SECTOR_NAME, jobrole.SECTORS, session)

        # subsector models
        subsector_models = get_table_models_filter_col(
            models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_NAME, jobrole.SUBSECTORS, session)

        # func_area models
        functional_area_models = get_table_models_filter_col(
            models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME, jobrole.FUNCTIONAL_AREAS, session)

        # fam models
        family_models = get_table_models_filter_col(
            models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_NAME, jobrole.FAMILIES, session)

        # skills models
        skill_models = get_table_models_filter_col(
            models.SKILL, models.SKILL.SKILL_NAME, jobrole.SKILLS, session)

        # transition models
        transition_job_models = get_table_models_filter_col(
            models.JOBROLE, models.JOBROLE.JOB_TITLE, jobrole.POTENTIAL_TRANSITION_JOBS, session)

        # Updating mapping
        if sector_models is not None:
            if len(sector_models) == len(jobrole.SECTORS):
                new_job_model.SECTOR.extend(sector_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Error in adding new Job Role: Sector not found")

        if subsector_models is not None:
            if len(subsector_models) == len(jobrole.SUBSECTORS):
                new_job_model.SUBSECTOR.extend(subsector_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Error in adding new Job Role: Subsector not found")

        if functional_area_models is not None:
            if len(functional_area_models) == len(jobrole.FUNCTIONAL_AREAS):

                for functional_area_model in functional_area_models:
                    functional_area_model.JOB_ROLES.append(new_job_model)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Error in adding new Job Role: Functional Area not found")

        if family_models is not None:
            if len(family_models) == len(jobrole.FAMILIES):
                for family_model in family_models:
                    family_model.JOB_ROLES.append(new_job_model)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Error in adding new Job Role: Job Family not found")

        if skill_models is not None:
            if len(skill_models) == len(jobrole.SKILLS):
                new_job_model.SKILLS.extend(skill_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Error in adding new Job Role: Skill not found")

        if transition_job_models is not None:
            new_job_model.parents.extend(transition_job_models)

        session.commit()

        def update_similarity():
            thread_session = get_session()
            try:
                thread_job_model = thread_session.query(models.JOBROLE).filter(
                    models.JOBROLE.JOB_TITLE == jobrole.JOB_TITLE).first()
                update_one_job_role_similarity(thread_job_model.JOB_ID)
                print("Added in similarity report")
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in updating similarity score while posting job: {e}")
            finally:
                thread_session.close()

        if not webscraped:
            similarity_thread = threading.Thread(target=update_similarity)
            similarity_thread.start()

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in adding new Job Role: {e}")
    finally:
        session.close()

# implements the logic for deleting a job role from the database. also handles deleting mapping
# relationships with sectors, functional areas, skills, etc.
def delete_job_role_on_id_impl(job_name: str, edited: bool = False):
    session = get_session()
    try:
        job_id = get_job_id_by_name(job_name, session)
        job_model = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_ID == job_id).first()

        return_obj = copy(job_model)

        # Delete similarity mapping
        delete_statement = models.t_JOB_SIMILARITY_REPORTS.delete().where(
            (models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job_id) |
            (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job_id)
        )
        session.execute(delete_statement)

        # Delete job-job mapping
        delete_statement = models.t_TRANSITION_ROLES.delete().where(
            (models.t_TRANSITION_ROLES.c.FROM_JOB_ID == job_id) |
            (models.t_TRANSITION_ROLES.c.TO_JOB_ID == job_id))
        session.execute(delete_statement)

        # Delete job-subsector mapping
        delete_statement = models.t_SUBSECTOR_JOB_MAPPING.delete().where(
            models.t_SUBSECTOR_JOB_MAPPING.c.JOB_ID == job_id)
        session.execute(delete_statement)

        # Delete job-sector mapping
        delete_statement = models.t_SECTOR_JOB_MAPPING.delete().where(
            models.t_SECTOR_JOB_MAPPING.c.JOB_ID == job_id)
        session.execute(delete_statement)

        # Delete job-skill mapping
        delete_statement = models.t_JOB_SKILL_MAPPING.delete().where(
            models.t_JOB_SKILL_MAPPING.c.JOB_ID == job_id)
        session.execute(delete_statement)

        # Delete job-func_area mapping
        delete_statement = models.t_JOB_FUNC_JOB_ROLE_MAPPING.delete().where(
            models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.JOB_ID == job_id)
        session.execute(delete_statement)

        # Delete job-fam mapping
        delete_statement = models.t_JOB_FAM_JOB_ROLE_MAPPING.delete().where(
            models.t_JOB_FAM_JOB_ROLE_MAPPING.c.JOB_NAME_ID == job_id)
        session.execute(delete_statement)

        session.delete(job_model)

        session.commit()

        # Adding in similarity report

        def update_delete_similarity():
            thread_session = get_session()
            try:
                response = get_all_filled_jobrole_table()
                all_jobs = json.loads(str(response.body.decode("utf-8")))

                refresh_similarity_in_db(all_jobs, thread_session)
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in updating similarity score while deleting job: {e}")
            finally:
                thread_session.close()

        if not edited:
            similarity_thread = threading.Thread(
                target=update_delete_similarity)
            similarity_thread.start()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in deleting job role: {e}")
    finally:
        session.close()

############## Put ENDPOINTS ###########


def update_job_role_impl(job_name: str, job: schemas.JobRoleBase):
    try:
        delete_job_role_on_id_impl(job_name, True)
        post_new_jobrole_impl(job)
    except Exception as e:
        raise HTTPException(400, f"Error in updating job role: {e}")
