import models
from db import get_session, get_engine
from utlis import get_json
import schemas
from crud import *
from .similarityHelpers import *

from sqlalchemy.sql import text
from sqlalchemy.exc import DBAPIError
from sqlalchemy import or_

from copy import copy
import json
import threading
import queue

from fastapi import APIRouter, Depends, HTTPException

from login_lib import verify_token

router = APIRouter()

task_queue = queue.Queue()
queue_lock = threading.Lock()

############## GET ENDPOINTS ###########

# retrieve all subsectors from the database
@router.get("/")
def get_all_subsectors():
    session = get_session()
    try:
        subsectors = session.query(models.SUBSECTOR).all()
        return get_json(subsectors)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving subsectors: {e}")
    finally:
        session.close()

# retrieves a detailed view of subsectors, including related sectors, job roles, and similarity scores.
@router.get("/view")
def get_filled_subsector_table():

    session = get_session()
    try:
        subsctr = aliased(models.SUBSECTOR)

        statement = select(
            models.SUBSECTOR.SUBSECTOR_ID.label('ID'),
            models.SUBSECTOR.SUBSECTOR_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Sectors'),
            models.SUBSECTOR.SUBSECTOR_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(models.SUBSECTOR.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.SUBSECTOR.MOST_SIMILAR_SUBSECTOR.label(
                'Most_Similar_Subsector'),
            subsctr.SUBSECTOR_NAME.label('MOST_SIMILAR_SUBSECTOR_NAME'),
        ).select_from(models.SUBSECTOR).\
            outerjoin(models.t_SECTOR_SUBSECTOR_MAPPING, models.t_SECTOR_SUBSECTOR_MAPPING.c.SUBSECTOR_ID == models.SUBSECTOR.SUBSECTOR_ID).\
            outerjoin(models.SECTOR, models.SECTOR.SECTOR_ID == models.t_SECTOR_SUBSECTOR_MAPPING.c.SECTOR_ID).\
            outerjoin(models.t_SUBSECTOR_JOB_MAPPING, models.t_SUBSECTOR_JOB_MAPPING.c.SUBSECTOR_ID == models.SUBSECTOR.SUBSECTOR_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_SUBSECTOR_JOB_MAPPING.c.JOB_ID).\
            outerjoin(subsctr, models.SUBSECTOR.MOST_SIMILAR_SUBSECTOR == subsctr.SUBSECTOR_ID).\
            group_by(models.SUBSECTOR.SUBSECTOR_ID).\
            order_by(models.SUBSECTOR.SUBSECTOR_NAME)

        result = session.execute(statement).fetchall()

        return get_json(result)

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving subsectors view: {e}")
    finally:
        session.close()


@router.get("/view/{id}")
def get_subsector_on_id(id: int):

    session = get_session()
    try:
        # alias for the subsector model for joins
        subsctr = aliased(models.SUBSECTOR)

        statement = select(
            models.SUBSECTOR.SUBSECTOR_ID.label('ID'),
            models.SUBSECTOR.SUBSECTOR_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SECTOR.SECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Sectors'),
            models.SUBSECTOR.SUBSECTOR_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(models.SUBSECTOR.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.SUBSECTOR.MOST_SIMILAR_SUBSECTOR.label(
                'Most_Similar_Subsector'),
            subsctr.SUBSECTOR_NAME.label('MOST_SIMILAR_SUBSECTOR_NAME'),
        ).select_from(models.SUBSECTOR).\
            outerjoin(models.t_SECTOR_SUBSECTOR_MAPPING, models.t_SECTOR_SUBSECTOR_MAPPING.c.SUBSECTOR_ID == models.SUBSECTOR.SUBSECTOR_ID).\
            outerjoin(models.SECTOR, models.SECTOR.SECTOR_ID == models.t_SECTOR_SUBSECTOR_MAPPING.c.SECTOR_ID).\
            outerjoin(models.t_SUBSECTOR_JOB_MAPPING, models.t_SUBSECTOR_JOB_MAPPING.c.SUBSECTOR_ID == models.SUBSECTOR.SUBSECTOR_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_SUBSECTOR_JOB_MAPPING.c.JOB_ID).\
            outerjoin(subsctr, models.SUBSECTOR.MOST_SIMILAR_SUBSECTOR == subsctr.SUBSECTOR_ID).\
            where(models.SUBSECTOR.SUBSECTOR_ID == id).\
            group_by(models.SUBSECTOR.SUBSECTOR_ID).\
            order_by(models.SUBSECTOR.SUBSECTOR_NAME)

        result = session.execute(statement).first()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving subsector by ID: {e}")
    finally:
        session.close()


def refresh_similarity_in_db_impl(all_subsectors, session):
    try:
        for subsector in all_subsectors:
            update_subsector_similarity_score_db(subsector['ID'], session)
        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in refreshing similarity of subsectors in db: {e}")

# updates similarity reports for all subsectors
@router.get("/update_all_subsector_similarity_reports")
def update_all_subsector_similarity():
    session = get_session()
    try:
        response = get_filled_subsector_table()
        all_subsectors = json.loads(str(response.body.decode("utf-8")))

        for subsector1_index in range(len(all_subsectors)):
            # for subsector1_index in range(3):
            for subsector2_index in range(len(all_subsectors)):
                # for subsector2_index in range(3):
                if subsector1_index <= subsector2_index:
                    continue
                subsector1_id = all_subsectors[subsector1_index]['ID']
                subsector2_id = all_subsectors[subsector2_index]['ID']
                similarity_score = get_similarity(
                    all_subsectors[subsector1_index], all_subsectors[subsector2_index], getSubsectorWeights())
                add_subsector_similarity_report(
                    subsector1_id, subsector2_id, similarity_score["similarity"], session)
                print(subsector1_index, ' < spacy + sklearn + nltk> ', subsector2_index, ': ',
                      round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_subsectors, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating all subsector similarity: {e}")
    finally:
        session.close()

# background worker function to process tasks from the queue
def task_worker():
    while True:
        task = task_queue.get()  # Get a task from the queue
        if task is None:
            break  # Exit condition
        try:
            task_type, task_data = task["type"], task["data"]
            if task_type == "POST":
                post_new_subsector_frontend_impl(**task_data)
            elif task_type == "DELETE":
                delete_subsector_on_id_impl(**task_data)
            elif task_type == "EDIT":
                update_subsector_impl(**task_data)
            elif task_type == "SIMILARITY":
                update_one_subsector_similarity_impl(**task_data)
            elif task_type == "REFRESH":
                print('refreshing state now')
                refresh_similarity_in_db_impl(**task_data)
        except Exception as e:
            print(f"Error processing task {task_type}: {e}")
        finally:
            task_queue.task_done()


# start the worker thread
worker_thread = threading.Thread(target=task_worker, daemon=True)
worker_thread.start()

# add a task to the queue for asynchronous processing
def enqueue_task(task_type, task_data):
    with queue_lock:
        task_queue.put({"type": task_type, "data": task_data})

# add a subsector to the task queue for processing
@router.post("/", dependencies=[Depends(verify_token)])
def post_new_subsector_frontend(subsectors: schemas.SubsectorBase, multithread: bool = True):
    enqueue_task("POST", {"subsectors": subsectors,
                 "multithread": multithread})
    return {"status": "queued", "message": "subsector posting task added to queue"}


# delete a subsector from the task queue for processing
@router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_subsector_on_id(id: int, edited: bool = False):
    session = get_session()
    try:
        subsector_name = get_subsector_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving subsector name: {e}")
    finally:
        session.close()

    enqueue_task(
        "DELETE", {"subsector_name": subsector_name, "edited": edited})
    return {"status": "queued", "message": "Subsector deletion task added to queue"}

# update a subsector in the task queue for processing
@router.put("/{id}", dependencies=[Depends(verify_token)])
def update_subsector(id: int, subsector: schemas.SubsectorBase, multithread: bool = True):
    session = get_session()
    try:
        subsector_name = get_subsector_name_by_id(id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving sector name: {e}")
    finally:
        session.close()

    exists = subsector_exists(subsector_name)
    if exists > 0:
        enqueue_task("EDIT", {"update_name": subsector_name,
                     "subsector": subsector, "multithread": multithread})
        return {"status": "queued", "message": "subsector update task added to queue"}
    raise HTTPException(400, f"subsector with id {id} does not exist")

# updates the similarity scores for a specific subsector by comparing it with all other subsectors
@router.get("/update_one_subsector_similarity_reports/{subsector_id}")
def update_one_subsector_similarity(subsector_id: int):
    enqueue_task("SIMILARITY", {"subsector_id": subsector_id})
    return {"status": "queued", "message": "Subsector similarity task added to queue"}


def refresh_similarity_in_db(all_subsectors, session):
    enqueue_task(
        "REFRESH", {"all_subsectors": all_subsectors, "session": session})
    return {"status": "queued", "message": "Subsector refresh task added to queue"}


# implementation for updating similarity scores of a specific subsector
def update_one_subsector_similarity_impl(subsector_id: int):
    session = get_session()
    try:
        # retrieve the target subsector details
        response1 = get_subsector_on_id(subsector_id)
        to_check_subsector = json.loads(str(response1.body.decode("utf-8")))

        to_check_id = subsector_id

        # retrieve all subsectors for comparison
        all_subsectors_response = get_filled_subsector_table()
        all_subsectors = json.loads(
            str(all_subsectors_response.body.decode("utf-8")))

        # compare the target subsector with all other subsectors
        for subsector1_index in range(len(all_subsectors)):
            subsector1_id = all_subsectors[subsector1_index]['ID']
            if subsector1_id == to_check_id:
                continue

            similarity_score = get_similarity(
                all_subsectors[subsector1_index], to_check_subsector, getSubsectorWeights())
            add_subsector_similarity_report(
                subsector1_id, to_check_id, similarity_score["similarity"], session)
            print(subsector1_id, ' <-> ', to_check_id, ': ',
                  round(similarity_score["similarity"]*100, 3), '%')

        # refresh all similarity scores 
        refresh_similarity_in_db(all_subsectors, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating one subsector similarity: {e}")
    finally:
        session.close()


############## POST ENDPOINTS ###########

# @router.post("/", dependencies=[Depends(verify_token)])
def post_new_subsector_frontend_impl(subsectors: schemas.SubsectorBase, multithread: bool = True):

    session = get_session()
    try:
        new_subsector = models.SUBSECTOR(
            SUBSECTOR_NAME=subsectors.SUBSECTOR_NAME,
            SUBSECTOR_DESC=subsectors.SUBSECTOR_DESC
        )

        create_table_entry(new_subsector, session)

        new_subsector_model = session.query(models.SUBSECTOR).filter(
            models.SUBSECTOR.SUBSECTOR_NAME == subsectors.SUBSECTOR_NAME).first()

        return_obj = copy(new_subsector_model)

        # existing sector
        sector_models = get_table_models_filter_col(
            models.SECTOR, models.SECTOR.SECTOR_NAME, subsectors.SECTOR, session)

        if sector_models is not None:
            if len(sector_models) == len(subsectors.SECTOR):
                new_subsector_model.SECTOR.extend(sector_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Not all sectors were found in the database")

        # Get job models by filtering on job title name
        job_models = get_table_models_filter_col(
            models.JOBROLE, models.JOBROLE.JOB_TITLE, subsectors.JOB_ROLES, session)

        if job_models is not None:
            if len(job_models) == len(subsectors.JOB_ROLES):
                new_subsector_model.JOB_ROLES.extend(job_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Not all job roles were found in the database")
    

        session.commit()

        def update_similarity():
            thread_session = get_session()
            try:
                thread_subsector_model = thread_session.query(models.SUBSECTOR).filter(
                    models.SUBSECTOR.SUBSECTOR_NAME == subsectors.SUBSECTOR_NAME).first()
                update_one_subsector_similarity(
                    thread_subsector_model.SUBSECTOR_ID)
                print("Added in similarity report")
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in updating similarity from posting new subsector: {e}")
            finally:
                thread_session.close()

        if multithread:

            similarity_thread = threading.Thread(target=update_similarity)
            similarity_thread.start()
        else:
            update_one_subsector_similarity(new_subsector_model.SUBSECTOR_ID)

        return get_json(return_obj)

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in adding new subsector: {e}")
    finally:
        session.close()

    return get_json(new_subsector_model)


############## DELETE ENDPOINTS ###########

# @router.delete("/{id}", dependencies=[Depends(verify_token)])
def delete_subsector_on_id_impl(subsector_name: str, edited: bool = False):

    session = get_session()
    try:
        id = get_subsector_id_by_name(subsector_name, session)
        print('ID FOUND: ', id)
        subsector_model = session.query(models.SUBSECTOR).filter(
            models.SUBSECTOR.SUBSECTOR_ID == id).first()

        return_obj = copy(subsector_model)

        # Delete similarity mapping
        delete_statement = models.t_SUBSECTOR_SIMILARITY_REPORTS.delete().where(
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == id) |
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == id)
        )
        session.execute(delete_statement)

        # Delete job-subsector mapping
        delete_statement = models.t_SUBSECTOR_JOB_MAPPING.delete().where(
            models.t_SUBSECTOR_JOB_MAPPING.c.SUBSECTOR_ID == id)
        session.execute(delete_statement)

        # Delete sector-subsector mapping
        delete_statement = models.t_SECTOR_SUBSECTOR_MAPPING.delete().where(
            models.t_SECTOR_SUBSECTOR_MAPPING.c.SUBSECTOR_ID == id)
        session.execute(delete_statement)

        session.delete(subsector_model)

        session.commit()

        # Adding in similarity report

        def update_delete_similarity():
            thread_session = get_session()
            try:
                response = get_filled_subsector_table()
                all_subsectors = json.loads(str(response.body.decode("utf-8")))

                refresh_similarity_in_db(all_subsectors, thread_session)
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in updating similarity from deleting subsector: {e}")
            finally:
                thread_session.close()

        if not edited:
            similarity_thread = threading.Thread(
                target=update_delete_similarity)
            similarity_thread.start()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in deleting subsector: {e}")
    finally:
        session.close()


############## Put ENDPOINTS ###########

# @router.put("/{id}", dependencies=[Depends(verify_token)])
def update_subsector_impl(update_name: str, subsector: schemas.SubsectorBase, multithread: bool = True):
    try:
        delete_subsector_on_id_impl(update_name, True)
        post_new_subsector_frontend_impl(subsector, multithread)
    except Exception as e:
        raise HTTPException(400, f"Error in updating subsector: {e}")
