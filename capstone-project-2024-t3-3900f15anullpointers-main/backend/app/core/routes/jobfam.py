import models
from db import get_session, get_engine
from utlis import get_json
import schemas

from sqlalchemy.sql import text

from fastapi import APIRouter, Depends, HTTPException

from copy import copy

from crud import *
from .similarityHelpers import *
import json

import threading
import queue

from login_lib import verify_token


router = APIRouter()

task_queue = queue.Queue()
queue_lock = threading.Lock()


############## GET ENDPOINTS ###########

# retrirve all the job families from the database
@router.get("/")
def get_all_jobfamily():

    session = get_session()
    try:
        job_families = session.query(models.JOBFAMILY).all()
        return get_json(job_families)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving job families: {e}")
    finally:
        session.close()

# retrirve a detailed view of the job families with related functional areas and job roles
@router.get("/view")
def get_filled_jobfam_table():

    session = get_session()
    try:
        fam = aliased(models.JOBFAMILY)

        statement = select(
            models.JOBFAMILY.JOB_FAM_ID.label('ID'),
            models.JOBFAMILY.JOB_FAM_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Functional_Areas'),
            models.JOBFAMILY.JOB_FAM_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(models.JOBFAMILY.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.JOBFAMILY.MOST_SIMILAR_FAMILY.label(
                'Most_Similar_Family'),
            fam.JOB_FAM_NAME.label('MOST_SIMILAR_FAMILY_NAME'),
        ).select_from(models.JOBFAMILY).\
            outerjoin(models.t_JOB_FAM_FUNC_MAPPING, models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FAM_ID == models.JOBFAMILY.JOB_FAM_ID).\
            outerjoin(models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FUNC_AREA_ID).\
            outerjoin(models.t_JOB_FAM_JOB_ROLE_MAPPING, models.t_JOB_FAM_JOB_ROLE_MAPPING.c.FAMILY_ID == models.JOBFAMILY.JOB_FAM_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_JOB_FAM_JOB_ROLE_MAPPING.c.JOB_NAME_ID).\
            outerjoin(fam, models.JOBFAMILY.MOST_SIMILAR_FAMILY == fam.JOB_FAM_ID).\
            group_by(models.JOBFAMILY.JOB_FAM_ID).\
            order_by(models.JOBFAMILY.JOB_FAM_NAME)

        result = session.execute(statement).fetchall()
        return get_json(result)

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving job families view: {e}")
    finally:
        session.close()

# get detals of a specific job familiy by id
@router.get("/view/{id}")
def get_job_fam_on_id(id: int):

    session = get_session()
    try:
        fam = aliased(models.JOBFAMILY)

        statement = select(
            models.JOBFAMILY.JOB_FAM_ID.label('ID'),
            models.JOBFAMILY.JOB_FAM_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Functional_Areas'),
            models.JOBFAMILY.JOB_FAM_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(models.JOBFAMILY.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.JOBFAMILY.MOST_SIMILAR_FAMILY.label(
                'Most_Similar_Family'),
            fam.JOB_FAM_NAME.label('MOST_SIMILAR_FAMILY_NAME'),
        ).select_from(models.JOBFAMILY).\
            outerjoin(models.t_JOB_FAM_FUNC_MAPPING, models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FAM_ID == models.JOBFAMILY.JOB_FAM_ID).\
            outerjoin(models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FUNC_AREA_ID).\
            outerjoin(models.t_JOB_FAM_JOB_ROLE_MAPPING, models.t_JOB_FAM_JOB_ROLE_MAPPING.c.FAMILY_ID == models.JOBFAMILY.JOB_FAM_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_JOB_FAM_JOB_ROLE_MAPPING.c.JOB_NAME_ID).\
            outerjoin(fam, models.JOBFAMILY.MOST_SIMILAR_FAMILY == fam.JOB_FAM_ID).\
            where(models.JOBFAMILY.JOB_FAM_ID == id).\
            group_by(models.JOBFAMILY.JOB_FAM_ID).\
            order_by(models.JOBFAMILY.JOB_FAM_NAME)

        result = session.execute(statement).first()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving job family by id: {e}")
    finally:
        session.close()


def refresh_similarity_in_db_impl(all_families, session):
    try:
        for family in all_families:
            update_family_similarity_score_db(family['ID'], session)
        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in refreshing job family similarity scores in DB: {e}")


@router.get("/update_all_family_similarity_reports")
def update_all_family_similarity():
    session = get_session()
    try:
        response = get_filled_jobfam_table()
        all_families = json.loads(str(response.body.decode("utf-8")))

        for family1_index in range(len(all_families)):
            # for family1_index in range(3):
            for family2_index in range(len(all_families)):
                # for family2_index in range(3):
                if family1_index <= family2_index:
                    continue
                family1_id = all_families[family1_index]['ID']
                family2_id = all_families[family2_index]['ID']
                similarity_score = get_similarity(
                    all_families[family1_index], all_families[family2_index], getFamilyWeights())
                add_family_similarity_report(
                    family1_id, family2_id, similarity_score["similarity"], session)
                print(family1_index, ' < spacy + sklearn + nltk> ', family2_index, ': ',
                      round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_families, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating job family similarity scores: {e}")
    finally:
        session.close()


def task_worker():
    while True:
        task = task_queue.get()  # Get a task from the queue
        if task is None:
            break  # Exit condition
        try:
            task_type, task_data = task["type"], task["data"]
            if task_type == "POST":
                post_new_job_fam_frontend_impl(**task_data)
            elif task_type == "DELETE":
                delete_job_fam_on_id_impl(**task_data)
            elif task_type == "EDIT":
                update_job_fam_impl(**task_data)
            elif task_type == "SIMILARITY":
                update_one_family_similarity_impl(**task_data)
            elif task_type == "REFRESH":
                print('refreshing state now')
                refresh_similarity_in_db_impl(**task_data)
        except Exception as e:
            print(f"Error processing task {task_type}: {e}")
        finally:
            task_queue.task_done()


# Start the worker thread
worker_thread = threading.Thread(target=task_worker, daemon=True)
worker_thread.start()


def enqueue_task(task_type, task_data):
    with queue_lock:
        task_queue.put({"type": task_type, "data": task_data})


@router.post("/", dependencies=[Depends(verify_token)])
def post_new_job_fam_frontend(job_fam: schemas.JobFamBase):
    enqueue_task("POST", {"job_fam": job_fam})
    return {"status": "queued", "message": "job family posting task added to queue"}


@router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_job_fam_on_id(id: int, edited: bool = False):
    session = get_session()
    try:
        family_name = get_family_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving family name: {e}")
    finally:
        session.close()

    enqueue_task(
        "DELETE", {"family_name": family_name, "edited": edited})
    return {"status": "queued", "message": "Job family deletion task added to queue"}


@router.put("/{id}", dependencies=[Depends(verify_token)])
def update_job_fam(id: int, job_fam: schemas.JobFamBase):
    session = get_session()
    try:
        family_name = get_family_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving family name: {e}")
    finally:
        session.close()

    exists = family_exists(family_name)
    if exists > 0:
        enqueue_task("EDIT", {"update_name": family_name,
                     "job_fam": job_fam})
        return {"status": "queued", "message": "Job family update task added to queue"}
    raise HTTPException(400, f"Job family with id {id} does not exist")


@router.get("/update_one_family_similarity_reports/{family_id}")
def update_one_family_similarity(family_id: int):
    enqueue_task("SIMILARITY", {"family_id": family_id})
    return {"status": "queued", "message": "Family similarity task added to queue"}


def refresh_similarity_in_db(all_families, session):
    enqueue_task(
        "REFRESH", {"all_families": all_families, "session": session})
    return {"status": "queued", "message": "Family refresh task added to queue"}


# @router.get("/update_one_family_similarity_reports/{family_id}")
def update_one_family_similarity_impl(family_id: int):
    session = get_session()
    try:

        response1 = get_job_fam_on_id(family_id)
        to_check_family = json.loads(str(response1.body.decode("utf-8")))

        to_check_id = family_id

        all_families_response = get_filled_jobfam_table()
        all_families = json.loads(
            str(all_families_response.body.decode("utf-8")))

        for family1_index in range(len(all_families)):
            family1_id = all_families[family1_index]['ID']
            if family1_id == to_check_id:
                continue

            similarity_score = get_similarity(
                all_families[family1_index], to_check_family, getFamilyWeights())
            add_family_similarity_report(
                family1_id, to_check_id, similarity_score["similarity"], session)
            print(family1_id, ' <-> ', to_check_id, ': ',
                  round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_families, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating one job family similarity score: {e}")
    finally:
        session.close()


############## POST ENDPOINTS ###########


# @router.post("/", dependencies=[Depends(verify_token)])
def post_new_job_fam_frontend_impl(job_fam: schemas.JobFamBase):

    session = get_session()
    try:
        new_job_fam = models.JOBFAMILY(
            JOB_FAM_NAME=job_fam.JOB_FAM_NAME,
            JOB_FAM_DESC=job_fam.JOB_FAM_DESC
        )

        create_table_entry(new_job_fam, session)

        new_job_fam_model = session.query(models.JOBFAMILY).filter(
            models.JOBFAMILY.JOB_FAM_NAME == job_fam.JOB_FAM_NAME).first()

        # get job models
        job_models = get_table_models_filter_col(
            models.JOBROLE, models.JOBROLE.JOB_TITLE, job_fam.JOB_ROLES, session)

        if job_models is not None:
            new_job_fam_model.JOB_ROLES.extend(job_models)

        # get func_area models
        func_area_models = get_table_models_filter_col(
            models.FUNCTIONALAREA, models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME, job_fam.FUNCAREA, session)

        if func_area_models is not None:
            new_job_fam_model.FUNCTIONAL_AREA.extend(func_area_models)

        session.commit()

        # Adding in similarity report
        print("Adding in similarity report")

        def update_similarity():
            thread_session = get_session()
            try:
                thread_job_fam_model = thread_session.query(models.JOBFAMILY).filter(
                    models.JOBFAMILY.JOB_FAM_NAME == job_fam.JOB_FAM_NAME).first()

                update_one_family_similarity(thread_job_fam_model.JOB_FAM_ID)
                print("Added in similarity report")
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in posting job family similarity: {e}")
            finally:
                thread_session.close()

        similarity_thread = threading.Thread(target=update_similarity)
        similarity_thread.start()

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in posting job family: {e}")
    finally:
        session.close()

    return get_json(new_job_fam_model)


############## DELETE ENDPOINTS ###########

# @router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_job_fam_on_id_impl(family_name: str, edited: bool = False):

    session = get_session()
    try:
        id = get_family_id_by_name(family_name, session)
        job_fam_model = session.query(models.JOBFAMILY).filter(
            models.JOBFAMILY.JOB_FAM_ID == id).first()

        return_obj = copy(job_fam_model)

        # Delete similarity mapping
        delete_statement = models.t_FAMILY_SIMILARITY_REPORTS.delete().where(
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == id) |
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == id)
        )
        session.execute(delete_statement)

        # Delete job-jobfam mapping
        delete_statement = models.t_JOB_FAM_JOB_ROLE_MAPPING.delete().where(
            models.t_JOB_FAM_JOB_ROLE_MAPPING.c.FAMILY_ID == id)
        session.execute(delete_statement)

        # Delete func-job_fam mapping
        delete_statement = models.t_JOB_FAM_FUNC_MAPPING.delete().where(
            models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FAM_ID == id)
        session.execute(delete_statement)

        session.delete(job_fam_model)

        session.commit()

        def update_delete_similarity():
            thread_session = get_session()
            try:
                response = get_filled_jobfam_table()
                all_jobfams = json.loads(str(response.body.decode("utf-8")))

                refresh_similarity_in_db(all_jobfams, thread_session)
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in deleting job family similarity: {e}")
            finally:
                thread_session.close()

        if not edited:
            similarity_thread = threading.Thread(
                target=update_delete_similarity)
            similarity_thread.start()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in deleting job family: {e}")
    finally:
        session.close()


############## Put ENDPOINTS ###########

# @router.put("/{id}", dependencies=[Depends(verify_token)])
def update_job_fam_impl(update_name: str, job_fam: schemas.JobFamBase):
    try:
        delete_job_fam_on_id_impl(update_name, True)
        post_new_job_fam_frontend_impl(job_fam)
    except Exception as e:
        raise HTTPException(400, f"Error in updating job family: {e}")
