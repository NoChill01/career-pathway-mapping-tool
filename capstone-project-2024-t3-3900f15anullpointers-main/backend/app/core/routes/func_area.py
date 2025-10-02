from sqlalchemy.sql import text

import models
from db import get_session
from utlis import get_json
import schemas

from crud import *
from .similarityHelpers import *

from fastapi import APIRouter, Depends, HTTPException

from copy import copy
import json
import threading
import queue

from login_lib import verify_token

router = APIRouter()

task_queue = queue.Queue()
queue_lock = threading.Lock()


############## GET ENDPOINTS ###########

# endpoint to retrieve all functional areas
@router.get("/")
def get_all_func_area():

    session = get_session()

    try:
        # query all the functional areas
        func_areas = session.query(models.FUNCTIONALAREA).all()
        return get_json(func_areas)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving Functional Areas: {e}")
    finally:
        session.close()

# endpoint to retrieve a detailed view of the functional areas with related job families and roles
@router.get("/view")
def get_filled_func_table():

    session = get_session()
    try:
        fnc_area = aliased(models.FUNCTIONALAREA)

        statement = select(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_ID.label('ID'),
            models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Families'),
            models.FUNCTIONALAREA.JOB_FUNC_AREA_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(
                models.FUNCTIONALAREA.SIMILARITY_SCORE * 100, 2), '%').label('Similarity_Score'),
            models.FUNCTIONALAREA.MOST_SIMILAR_FUNCTIONAL_AREA.label(
                'Most_Similar_Functional_Area'),
            fnc_area.JOB_FUNC_AREA_NAME.label(
                'MOST_SIMILAR_FUNCTIONAL_AREA_NAME'),
        ).select_from(models.FUNCTIONALAREA).\
            outerjoin(models.t_JOB_FAM_FUNC_MAPPING, models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FUNC_AREA_ID == models.FUNCTIONALAREA.JOB_FUNC_AREA_ID).\
            outerjoin(models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_ID == models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FAM_ID).\
            outerjoin(models.t_JOB_FUNC_JOB_ROLE_MAPPING, models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.FUNC_ID == models.FUNCTIONALAREA.JOB_FUNC_AREA_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.JOB_ID).\
            outerjoin(fnc_area, fnc_area.JOB_FUNC_AREA_ID == models.FUNCTIONALAREA.MOST_SIMILAR_FUNCTIONAL_AREA).\
            group_by(models.FUNCTIONALAREA.JOB_FUNC_AREA_ID).\
            order_by(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME)

        result = session.execute(statement).fetchall()

        return get_json(result)

    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in retrieving Functional Areas view: {e}")
    finally:
        session.close()


# retrieve a specific functional area by id
@router.get("/view/{id}")
def get_func_by_id(id: int):

    session = get_session()
    try:
        fnc_area = aliased(models.FUNCTIONALAREA)

        statement = select(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_ID.label('ID'),
            models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBFAMILY.JOB_FAM_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Families'),
            models.FUNCTIONALAREA.JOB_FUNC_AREA_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(
                models.FUNCTIONALAREA.SIMILARITY_SCORE * 100, 2), '%').label('Similarity_Score'),
            models.FUNCTIONALAREA.MOST_SIMILAR_FUNCTIONAL_AREA.label(
                'Most_Similar_Functional_Area'),
            fnc_area.JOB_FUNC_AREA_NAME.label(
                'MOST_SIMILAR_FUNCTIONAL_AREA_NAME'),
        ).select_from(models.FUNCTIONALAREA).\
            outerjoin(models.t_JOB_FAM_FUNC_MAPPING, models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FUNC_AREA_ID == models.FUNCTIONALAREA.JOB_FUNC_AREA_ID).\
            outerjoin(models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_ID == models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FAM_ID).\
            outerjoin(models.t_JOB_FUNC_JOB_ROLE_MAPPING, models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.FUNC_ID == models.FUNCTIONALAREA.JOB_FUNC_AREA_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.JOB_ID).\
            outerjoin(fnc_area, fnc_area.JOB_FUNC_AREA_ID == models.FUNCTIONALAREA.MOST_SIMILAR_FUNCTIONAL_AREA).\
            where(models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == id).\
            group_by(models.FUNCTIONALAREA.JOB_FUNC_AREA_ID).\
            order_by(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME)

        result = session.execute(statement).first()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in retrieving Functional Area by id: {e}")
    finally:
        session.close()


def refresh_similarity_in_db_impl(all_functional_areas, session):
    try:
        for functional_area in all_functional_areas:
            update_functional_area_similarity_score_db(
                functional_area['ID'], session)
        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in refreshing functional area similarity in DB: {e}")


@router.get("/update_all_functional_area_similarity_reports")
def update_all_functional_area_similarity():
    session = get_session()
    try:
        response = get_filled_func_table()
        all_functional_areas = json.loads(str(response.body.decode("utf-8")))

        for functional_area1_index in range(len(all_functional_areas)):
            # for functional_area1_index in range(3):
            for functional_area2_index in range(len(all_functional_areas)):
                # for functional_area2_index in range(3):
                if functional_area1_index <= functional_area2_index:
                    continue
                functional_area1_id = all_functional_areas[functional_area1_index]['ID']
                functional_area2_id = all_functional_areas[functional_area2_index]['ID']
                similarity_score = get_similarity(
                    all_functional_areas[functional_area1_index], all_functional_areas[functional_area2_index], getFunctionalAreaWeights())
                add_functional_area_similarity_report(
                    functional_area1_id, functional_area2_id, similarity_score["similarity"], session)
                print(functional_area1_index, ' < spacy + sklearn + nltk> ', functional_area2_index, ': ',
                      round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_functional_areas, session)
        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating all functional area similarity: {e}")
    finally:
        session.close()

# worker function to process tasks in the queue
def task_worker():
    while True:
        task = task_queue.get()  # Get a task from the queue
        if task is None:
            break  # Exit condition
        try:
            task_type, task_data = task["type"], task["data"]
            if task_type == "POST":
                post_new_func_area_frontend_impl(**task_data)
            elif task_type == "DELETE":
                delete_func_area_on_id_impl(**task_data)
            elif task_type == "EDIT":
                update_func_area_impl(**task_data)
            elif task_type == "SIMILARITY":
                update_one_functional_area_similarity_impl(**task_data)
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

# helpr funvtion to add tasks to the queue
def enqueue_task(task_type, task_data):
    with queue_lock:
        task_queue.put({"type": task_type, "data": task_data})


@router.post("/", dependencies=[Depends(verify_token)])
def post_new_func_area_frontend(func_area: schemas.FunctionalAreaBase, multithread: bool = True):
    enqueue_task("POST", {"func_area": func_area,
                 "multithread": multithread})
    return {"status": "queued", "message": "Functional area posting task added to queue"}


@router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_func_area_on_id(id: int, edited: bool = False):
    session = get_session()
    try:
        func_area_name = get_functional_area_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in retrieving functional area name: {e}")
    finally:
        session.close()

    enqueue_task(
        "DELETE", {"func_area_name": func_area_name, "edited": edited})
    return {"status": "queued", "message": "Functional area deletion task added to queue"}


@router.put("/{id}", dependencies=[Depends(verify_token)])
def update_func_area(id: int, func_area: schemas.FunctionalAreaBase):
    session = get_session()
    try:
        functional_area_name = get_functional_area_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in retrieving functional area name: {e}")
    finally:
        session.close()

    exists = functional_area_exists(functional_area_name)
    if exists > 0:
        enqueue_task(
            "EDIT", {"update_name": functional_area_name, "func_area": func_area})
        return {"status": "queued", "message": "Functional area update task added to queue"}
    raise HTTPException(400, f"Functional area with id {id} does not exist")


@router.get("/update_one_functional_area_similarity_reports/{functional_area_id}")
def update_one_functional_area_similarity(functional_area_id: int):
    enqueue_task("SIMILARITY", {"functional_area_id": functional_area_id})
    return {"status": "queued", "message": "Functional area similarity task added to queue"}


def refresh_similarity_in_db(all_functional_areas, session):
    enqueue_task(
        "REFRESH", {"all_functional_areas": all_functional_areas, "session": session})
    return {"status": "queued", "message": "Functional area refresh task added to queue"}


# @router.get("/update_one_functional_area_similarity_reports/{functional_area_id}")
def update_one_functional_area_similarity_impl(functional_area_id: int):

    session = get_session()
    try:

        response1 = get_func_by_id(functional_area_id)
        to_check_functional_area = json.loads(
            str(response1.body.decode("utf-8")))

        to_check_id = functional_area_id

        all_functional_areas_response = get_filled_func_table()
        all_functional_areas = json.loads(
            str(all_functional_areas_response.body.decode("utf-8")))

        for functional_area1_index in range(len(all_functional_areas)):
            functional_area1_id = all_functional_areas[functional_area1_index]['ID']
            if functional_area1_id == to_check_id:
                continue

            similarity_score = get_similarity(
                all_functional_areas[functional_area1_index], to_check_functional_area, getFunctionalAreaWeights())
            add_functional_area_similarity_report(
                functional_area1_id, to_check_id, similarity_score["similarity"], session)
            print(functional_area1_id, ' <-> ', to_check_id, ': ',
                  round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_functional_areas, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating one functional area similarity: {e}")
    finally:
        session.close()


############## POST ENDPOINTS ###########

# @router.post("/", dependencies=[Depends(verify_token)])
def post_new_func_area_frontend_impl(func_area: schemas.FunctionalAreaBase, multithread: bool = True):

    session = get_session()

    try:
        new_func_area = models.FUNCTIONALAREA(
            JOB_FUNC_AREA_NAME=func_area.JOB_FUNC_AREA_NAME,
            JOB_FUNC_AREA_DESC=func_area.JOB_FUNC_AREA_DESC
        )

        create_table_entry(new_func_area, session)

        new_func_area_model = session.query(models.FUNCTIONALAREA).filter(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME == func_area.JOB_FUNC_AREA_NAME).first()

        # get job models
        job_models = get_table_models_filter_col(
            models.JOBROLE, models.JOBROLE.JOB_TITLE, func_area.JOB_ROLES, session)

        if job_models is not None:
            new_func_area_model.JOB_ROLES.extend(job_models)

        # get job_fam models
        job_fam_models = get_table_models_filter_col(
            models.JOBFAMILY, models.JOBFAMILY.JOB_FAM_NAME, func_area.JOBFAM, session)

        if job_fam_models is not None:
            new_func_area_model.JOBFAM.extend(job_fam_models)

        session.commit()

        # Adding in similarity report
        print("Adding in similarity report")

        def update_similarity():
            thread_session = get_session()
            try:
                thread_func_area_model = thread_session.query(models.FUNCTIONALAREA).filter(
                    models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME == func_area.JOB_FUNC_AREA_NAME).first()
                update_one_functional_area_similarity(
                    thread_func_area_model.JOB_FUNC_AREA_ID)
                print("Added in similarity report")
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in adding similarity report from posting functional area: {e}")
            finally:
                thread_session.close()
        if multithread:
            similarity_thread = threading.Thread(target=update_similarity)
            similarity_thread.start()
        else:
            update_one_functional_area_similarity(
                new_func_area_model.JOB_FUNC_AREA_ID)

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in adding new Functional Area: {e}")
    finally:
        session.close()


############## DELETE ENDPOINTS ###########

# @router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_func_area_on_id_impl(func_area_name: str, edited: bool = False):

    session = get_session()
    try:
        id = get_functional_area_id_by_name(func_area_name, session)
        func_area_model = session.query(models.FUNCTIONALAREA).filter(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == id).first()

        return_obj = copy(func_area_model)

        # Delete similarity mapping
        delete_statement = models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.delete().where(
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == id) |
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID == id)
        )
        session.execute(delete_statement)

        # Delete job-func_area mapping
        delete_statement = models.t_JOB_FUNC_JOB_ROLE_MAPPING.delete().where(
            models.t_JOB_FUNC_JOB_ROLE_MAPPING.c.FUNC_ID == id)
        session.execute(delete_statement)

        # Delete func_area-job_fam mapping
        delete_statement = models.t_JOB_FAM_FUNC_MAPPING.delete().where(
            models.t_JOB_FAM_FUNC_MAPPING.c.JOB_FUNC_AREA_ID == id)
        session.execute(delete_statement)

        session.delete(func_area_model)

        session.commit()

        # Adding in similarity report

        def update_delete_similarity():
            thread_session = get_session()
            try:
                response = get_filled_func_table()
                all_func_areas = json.loads(str(response.body.decode("utf-8")))

                refresh_similarity_in_db(all_func_areas, thread_session)
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in deleting similarity report from deleting functional area: {e}")
            finally:
                thread_session.close()

        if not edited:
            similarity_thread = threading.Thread(
                target=update_delete_similarity)
            similarity_thread.start()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in deleting Functional Area: {e}")
    finally:
        session.close()

############## Put ENDPOINTS ###########


# @router.put("/{id}", dependencies=[Depends(verify_token)])
def update_func_area_impl(update_name: str, func_area: schemas.FunctionalAreaBase):
    try:
        delete_func_area_on_id_impl(update_name, True)
        post_new_func_area_frontend_impl(func_area)
    except Exception as e:
        raise HTTPException(400, f"Error in updating Functional Area: {e}")
