from sqlalchemy.sql import text
from sqlalchemy.exc import DBAPIError
from crud import *
from .similarityHelpers import *

import models
from models import SECTOR, SUBSECTOR, JOBROLE
from db import get_session, get_conn, get_engine
from utlis import get_json
import schemas
import json

from sqlalchemy import or_
import threading
import queue

from fastapi import APIRouter, Depends, HTTPException

from copy import copy

from sqlalchemy.sql import func
from login_lib import verify_token

router = APIRouter()


task_queue = queue.Queue()
queue_lock = threading.Lock()


############## SECTOR ENDPOINTS ###########

# retrieve all the sectors from the database
@router.get("/")
def get_all_sectors():
    session = get_session()
    try:
        sectors = session.query(models.SECTOR).all()
        return get_json(sectors)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving sectors: {e}")
    finally:
        session.close()


# retrieve a detailed view of the sectors, including the related subsectors and job roles
@router.get("/view")
def get_filled_sector_table():

    session = get_session()
    try:
        sctr = aliased(models.SECTOR)

        statement = select(
            models.SECTOR.SECTOR_ID.label('ID'),
            models.SECTOR.SECTOR_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Sub_Sectors'),
            models.SECTOR.SECTOR_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(models.SECTOR.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.SECTOR.MOST_SIMILAR_SECTOR.label('Most_Similar_Sector'),
            sctr.SECTOR_NAME.label('MOST_SIMILAR_SECTOR_NAME'),
        ).select_from(models.SECTOR).\
            outerjoin(models.t_SECTOR_SUBSECTOR_MAPPING, models.t_SECTOR_SUBSECTOR_MAPPING.c.SECTOR_ID == models.SECTOR.SECTOR_ID).\
            outerjoin(models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_ID == models.t_SECTOR_SUBSECTOR_MAPPING.c.SUBSECTOR_ID).\
            outerjoin(models.t_SECTOR_JOB_MAPPING, models.t_SECTOR_JOB_MAPPING.c.SECTOR_ID == models.SECTOR.SECTOR_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_SECTOR_JOB_MAPPING.c.JOB_ID).\
            outerjoin(sctr, sctr.SECTOR_ID == models.SECTOR.MOST_SIMILAR_SECTOR).\
            group_by(models.SECTOR.SECTOR_ID).\
            order_by(models.SECTOR.SECTOR_NAME)

        result = session.execute(statement).fetchall()
        return get_json(result)

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving sectors view: {e}")
    finally:
        session.close()

# retrirve a sector by its id
@router.get("/view/{id}")
def get_sector_by_id(id: int):

    session = get_session()
    try:
        sctr = aliased(models.SECTOR)

        statement = select(
            models.SECTOR.SECTOR_ID.label('ID'),
            models.SECTOR.SECTOR_NAME.label('Name'),
            func.replace(func.substr(func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.SUBSECTOR.SUBSECTOR_NAME), ' | ')) - 3), ' | ,', ' | ').label('Related_Sub_Sectors'),
            models.SECTOR.SECTOR_DESC.label('Description'),
            func.replace(func.substr(func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | '), 1, func.length(
                func.group_concat(func.distinct(models.JOBROLE.JOB_TITLE), ' | ')) - 3), ' | ,', ' | ').label('Related_Job_Roles'),
            func.concat(func.round(models.SECTOR.SIMILARITY_SCORE *
                        100, 2), '%').label('Similarity_Score'),
            models.SECTOR.MOST_SIMILAR_SECTOR.label('Most_Similar_Sector'),
            sctr.SECTOR_NAME.label('MOST_SIMILAR_SECTOR_NAME'),
        ).select_from(models.SECTOR).\
            outerjoin(models.t_SECTOR_SUBSECTOR_MAPPING, models.t_SECTOR_SUBSECTOR_MAPPING.c.SECTOR_ID == models.SECTOR.SECTOR_ID).\
            outerjoin(models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_ID == models.t_SECTOR_SUBSECTOR_MAPPING.c.SUBSECTOR_ID).\
            outerjoin(models.t_SECTOR_JOB_MAPPING, models.t_SECTOR_JOB_MAPPING.c.SECTOR_ID == models.SECTOR.SECTOR_ID).\
            outerjoin(models.JOBROLE, models.JOBROLE.JOB_ID == models.t_SECTOR_JOB_MAPPING.c.JOB_ID).\
            outerjoin(sctr, sctr.SECTOR_ID == models.SECTOR.MOST_SIMILAR_SECTOR).\
            where(models.SECTOR.SECTOR_ID == id).\
            group_by(models.SECTOR.SECTOR_ID).\
            order_by(models.SECTOR.SECTOR_NAME)

        result = session.execute(statement).first()
        return get_json(result)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving sector by id: {e}")
    finally:
        session.close()

# updates the similarity score of all sectors in the database
def refresh_similarity_in_db_impl(all_sectors, session):
    try:
        for sector in all_sectors:
            update_sector_similarity_score_db(sector['ID'], session)
        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in refreshing similarity of sectors in db: {e}")

# updates the similarity reports of all sectors in the database by comparing each pair
@router.get("/update_all_sector_similarity_reports")
def update_all_sector_similarity():
    session = get_session()
    try:
        response = get_filled_sector_table()
        all_sectors = json.loads(str(response.body.decode("utf-8")))

        for sector1_index in range(len(all_sectors)):
            # for sector1_index in range(3):
            for sector2_index in range(len(all_sectors)):
                # for sector2_index in range(3):
                if sector1_index <= sector2_index:
                    continue
                sector1_id = all_sectors[sector1_index]['ID']
                sector2_id = all_sectors[sector2_index]['ID']
                similarity_score = get_similarity(
                    all_sectors[sector1_index], all_sectors[sector2_index], getSectorWeights())
                add_sector_similarity_report(
                    sector1_id, sector2_id, similarity_score["similarity"], session)
                print(sector1_index, ' < spacy + sklearn + nltk> ', sector2_index, ': ',
                      round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_sectors, session)

        session.commit()
        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating all sector similarity: {e}")
    finally:
        session.close()

# backgrond worker function to process tasks from the tasks queue
def task_worker():
    while True:
        task = task_queue.get()  # Get a task from the queue
        if task is None:
            break  # Exit condition
        try:
            task_type, task_data = task["type"], task["data"]
            if task_type == "POST":
                post_new_sector_frontend_impl(**task_data)
            elif task_type == "DELETE":
                delete_sector_on_id_impl(**task_data)
            elif task_type == "EDIT":
                update_sector_impl(**task_data)
            elif task_type == "SIMILARITY":
                update_one_sector_similarity_impl(**task_data)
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

# adds a new sector to the database and this task is added to the task queue
@router.post("/", dependencies=[Depends(verify_token)])
def post_new_sector_frontend(sectors: schemas.SectorBase, multithread: bool = True):
    enqueue_task("POST", {"sectors": sectors, "multithread": multithread})
    return {"status": "queued", "message": "sector posting task added to queue"}


# deletes a sector from the database and this task is added to the task queue
@router.delete("/{sector_id}", dependencies=[Depends(verify_token)])
def delete_sector_on_id(sector_id: int, edited: bool = False):
    session = get_session()
    try:
        sector_name = get_sector_name_by_id(sector_id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving sector name: {e}")
    finally:
        session.close()

    enqueue_task("DELETE", {"sector_name": sector_name, "edited": edited})
    return {"status": "queued", "message": "Sector deletion task added to queue"}

# updates a sector in the database and this task is added to the task queue
@router.put("/{update_id}", dependencies=[Depends(verify_token)])
def update_sector(update_id: int, sector: schemas.SectorBase,  multithread: bool = True):
    session = get_session()
    try:
        sector_name = get_sector_name_by_id(update_id, session)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in retrieving sector name: {e}")
    finally:
        session.close()

    exists = sector_exists(sector_name)
    if exists > 0:
        enqueue_task("EDIT", {"update_name": sector_name,
                     "sector": sector, "multithread": multithread})
        return {"status": "queued", "message": "sector update task added to queue"}
    raise HTTPException(400, f"sector with id {update_id} does not exist")


@router.get("/update_one_sector_similarity_reports/{sector_id}")
def update_one_sector_similarity(sector_id: int):
    enqueue_task("SIMILARITY", {"sector_id": sector_id})
    return {"status": "queued", "message": "Sector similarity task added to queue"}


def refresh_similarity_in_db(all_sectors, session):
    enqueue_task("REFRESH", {"all_sectors": all_sectors, "session": session})
    return {"status": "queued", "message": "Sector refresh task added to queue"}


# updates the similarity score for a specific sector by comparing it with all other sectors
def update_one_sector_similarity_impl(sector_id: int):
    session = get_session()
    try:

        response1 = get_sector_by_id(sector_id)
        to_check_sector = json.loads(str(response1.body.decode("utf-8")))

        to_check_id = sector_id

        all_sectors_response = get_filled_sector_table()
        all_sectors = json.loads(
            str(all_sectors_response.body.decode("utf-8")))

        for sector1_index in range(len(all_sectors)):
            sector1_id = all_sectors[sector1_index]['ID']
            if sector1_id == to_check_id:
                continue

            similarity_score = get_similarity(
                all_sectors[sector1_index], to_check_sector, getSectorWeights())
            add_sector_similarity_report(
                sector1_id, to_check_id, similarity_score["similarity"], session)
            print(sector1_id, ' <-> ', to_check_id, ': ',
                  round(similarity_score["similarity"]*100, 3), '%')

        refresh_similarity_in_db(all_sectors, session)

        session.commit()

        return get_json("success")
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in updating one sector similarity: {e}")
    finally:
        session.close()

############## POST ENDPOINTS ###########


# @router.post("/", dependencies=[Depends(verify_token)])
def post_new_sector_frontend_impl(sectors: schemas.SectorBase, multithread: bool = True):

    session = get_session()
    try:
        new_sector = models.SECTOR(
            SECTOR_NAME=sectors.SECTOR_NAME,
            SECTOR_DESC=sectors.SECTOR_DESC
        )

        create_table_entry(new_sector, session)

        new_sector_model = session.query(models.SECTOR).filter(
            models.SECTOR.SECTOR_NAME == sectors.SECTOR_NAME).first()

        return_obj = copy(new_sector_model)

        # Get subsector models
        subsector_models = get_table_models_filter_col(
            models.SUBSECTOR, models.SUBSECTOR.SUBSECTOR_NAME, sectors.SUBSECTORS, session)

        if subsector_models is not None:
            if len(subsector_models) == len(sectors.SUBSECTORS):
                new_sector_model.SUBSECTOR.extend(subsector_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Some subsectors do not exist in the database")

        # get job models
        job_models = get_table_models_filter_col(
            models.JOBROLE, models.JOBROLE.JOB_TITLE, sectors.JOB_ROLES, session)

        if job_models is not None:

            if len(job_models) == len(sectors.JOB_ROLES):

                new_sector_model.JOB_ROLES.extend(job_models)
            else:
                session.rollback()
                raise HTTPException(
                    400, "Some job roles do not exist in the database")

        session.commit()

        def update_similarity():
            thread_session = get_session()
            try:
                thread_sector_model = thread_session.query(models.SECTOR).filter(
                    models.SECTOR.SECTOR_NAME == sectors.SECTOR_NAME).first()
                update_one_sector_similarity(thread_sector_model.SECTOR_ID)
                print("Added in similarity report")
            except Exception as e:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in updating similarity of sector in db from posting: {e}")
            finally:
                thread_session.close()

        if multithread:

            similarity_thread = threading.Thread(target=update_similarity)
            similarity_thread.start()
        else:
            update_one_sector_similarity(new_sector_model.SECTOR_ID)

        return get_json(return_obj)

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in adding new Sector: {e}")
    finally:
        session.close()

############## DELETE ENDPOINTS ###########


# @router.delete("/{sector_id}", dependencies=[Depends(verify_token)])
def delete_sector_on_id_impl(sector_name: str, edited: bool = False):
    session = get_session()
    try:
        sector_id = get_sector_id_by_name(sector_name, session)
        sector_model = session.query(models.SECTOR).filter(
            models.SECTOR.SECTOR_ID == sector_id).first()

        return_obj = copy(sector_model)

        # Delete similarity mapping
        delete_statement = models.t_SECTOR_SIMILARITY_REPORTS.delete().where(
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector_id) |
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector_id)
        )
        session.execute(delete_statement)

        # Delete job-subsector mapping
        delete_statement = models.t_SECTOR_JOB_MAPPING.delete().where(
            models.t_SECTOR_JOB_MAPPING.c.SECTOR_ID == sector_id)
        session.execute(delete_statement)

        # Delete sector-subsector mapping
        delete_statement = models.t_SECTOR_SUBSECTOR_MAPPING.delete().where(
            models.t_SECTOR_SUBSECTOR_MAPPING.c.SECTOR_ID == sector_id)
        session.execute(delete_statement)

        session.delete(sector_model)

        session.commit()

        # Adding in similarity report

        def update_delete_similarity():
            thread_session = get_session()
            try:
                response = get_filled_sector_table()
                all_sectors = json.loads(str(response.body.decode("utf-8")))

                refresh_similarity_in_db(all_sectors, thread_session)
            except:
                thread_session.rollback()
                raise HTTPException(
                    400, f"Error in refreshing similarity of sectors in db from deleting: {e}")
            finally:
                thread_session.close()

        if not edited:
            similarity_thread = threading.Thread(
                target=update_delete_similarity)
            similarity_thread.start()

        return get_json(return_obj)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in deleting sector by id: {e}")
    finally:
        session.close()

############## Put ENDPOINTS ###########


# @router.put("/{update_id}", dependencies=[Depends(verify_token)])
def update_sector_impl(update_name: str, sector: schemas.SectorBase,  multithread: bool = True):
    try:
        delete_sector_on_id_impl(update_name, True)
        post_new_sector_frontend_impl(sector, multithread)
    except Exception as e:
        raise HTTPException(400, f"Error in updating sector: {e}")
