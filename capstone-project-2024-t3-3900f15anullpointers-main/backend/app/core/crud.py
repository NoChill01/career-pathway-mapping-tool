from fastapi import HTTPException
import schemas
import models
from db import get_session, get_engine
from utlis import get_json
from sqlalchemy.sql import text, insert, update, select, func
from sqlalchemy.exc import DBAPIError

from sqlalchemy import or_

from sqlalchemy.orm import Session, aliased
import json


# Function to create the table entry and adding it into the database
def create_table_entry(model, session: Session):
    try:
        session.add(model)
        return get_json("success")
    except Exception as e:
        raise HTTPException(400, f"Error in creating table entry: {e}")

# Function to create mapping table entry and adding it into the database
def map_one_to_many(one_id: int, many_ids: list[int], one_id_col: str, many_id_col: str, mapping_table: models.Table):

    session = get_session()
    try:
        for id in many_ids:
            one_to_many_mapping = {
                one_id_col: one_id,
                many_id_col: id
            }

            insert_statement = insert(
                mapping_table).values(one_to_many_mapping)

            session.execute(insert_statement)

        session.commit()
        return get_json("success")

    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in mapping one to many: {e}")
    finally:
        session.close()

# Generic table Query Search when filtering on a list of column vals
def get_table_col_filter_col(model, filter_col: models.Column, col_vals, result_col: str):

    session = get_session()

    try:
        filter = [filter_col == val for val in col_vals]

        models = session.query(model).where(or_(*filter)).all()

        ids = [getattr(model, result_col) for model in models]

        return ids
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in getting table column filter column: {e}")
    finally:
        session.close()

# Retrieve records from the specified table model based on a filter column and its values.
def get_table_models_filter_col(model, filter_col: models.Column, col_vals, session: Session):

    try:
        filter = [filter_col == val for val in col_vals]
        if not filter:
            return None

        if filter == []:
            return []

        models = session.query(model).where(or_(*filter)).all()

        return models
    except Exception as e:
        raise HTTPException(
            400, f"Error in getting table models filter column: {e}")

# Get the Job ID From the Job Title
def get_job_id_by_name(title: str, session: Session):
    try:
        return session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_TITLE == title).first().JOB_ID
    except Exception as e:
        raise HTTPException(400, f"Error in getting job id by name: {e}")

# Get the Sector ID From the Sector Name
def get_sector_id_by_name(title: str, session: Session):
    try:
        return session.query(models.SECTOR).filter(
            models.SECTOR.SECTOR_NAME == title).first().SECTOR_ID
    except Exception as e:
        raise HTTPException(400, f"Error in getting sector id by name: {e}")

# Get the Subsector ID From the Subsector Name
def get_subsector_id_by_name(title: str, session: Session):
    try:
        return session.query(models.SUBSECTOR).filter(
            models.SUBSECTOR.SUBSECTOR_NAME == title).first().SUBSECTOR_ID
    except Exception as e:
        raise HTTPException(400, f"Error in getting subsector id by name: {e}")

# Get the Family ID From the Family Name
def get_family_id_by_name(title: str, session: Session):
    try:
        return session.query(models.JOBFAMILY).filter(
            models.JOBFAMILY.JOB_FAM_NAME == title).first().JOB_FAM_ID
    except Exception as e:
        raise HTTPException(400, f"Error in getting family id by name: {e}")

# Get the Functional Area ID From the Functional Area Name
def get_functional_area_id_by_name(title: str, session: Session):
    try:
        return session.query(models.FUNCTIONALAREA).filter(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME == title).first().JOB_FUNC_AREA_ID
    except Exception as e:
        raise HTTPException(
            400, f"Error in getting functional area id by name: {e}")

# Get the Job Role entity by ID
def get_job_by_id(job_id: int, session: Session):
    try:
        return session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_ID == job_id).first()
    except Exception as e:
        raise HTTPException(400, f"Error in getting job by id: {e}")

# Get the approval status of a job role by ID
def get_approval_status_by_id(job_id: int, session: Session):
    try:
        return session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_ID == job_id).first().APPROVAL_STATUS
    except Exception as e:
        raise HTTPException(
            400, f"Error in getting approval status by id: {e}")

# Get the Job Title by ID
def get_job_name_by_id(job_id: int, session: Session):
    try:
        return session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_ID == job_id).first().JOB_TITLE
    except Exception as e:
        raise HTTPException(400, f"Error in getting job name by id: {e}")

# Get the Sector Name by ID
def get_sector_name_by_id(sector_id: int, session: Session):
    try:
        return session.query(models.SECTOR).filter(
            models.SECTOR.SECTOR_ID == sector_id).first().SECTOR_NAME
    except Exception as e:
        raise HTTPException(400, f"Error in getting sector name by id: {e}")

# Get the Subsector Name by ID
def get_subsector_name_by_id(subsector_id: int, session: Session):
    try:
        return session.query(models.SUBSECTOR).filter(
            models.SUBSECTOR.SUBSECTOR_ID == subsector_id).first().SUBSECTOR_NAME
    except Exception as e:
        raise HTTPException(400, f"Error in getting subsector name by id: {e}")

# Get the Family Name by ID
def get_family_name_by_id(family_id: int, session: Session):
    try:
        return session.query(models.JOBFAMILY).filter(
            models.JOBFAMILY.JOB_FAM_ID == family_id).first().JOB_FAM_NAME
    except Exception as e:
        raise HTTPException(400, f"Error in getting family name by id: {e}")

# Get the Functional Area Name by ID
def get_functional_area_name_by_id(functional_area_id: int, session: Session):
    try:
        return session.query(models.FUNCTIONALAREA).filter(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == functional_area_id).first().JOB_FUNC_AREA_NAME
    except Exception as e:
        raise HTTPException(400, f"Error in getting family name by id: {e}")

# Add job similarity report to the database
# if the report already exists, update the similarity score
# else, add a new report in the report table
def add_job_similarity_report(job1_id: int, job2_id: int, similarity_score: float, session: Session):
    try:
        similarity_report = {
            "JOB_1_ID": job1_id,
            "JOB_2_ID": job2_id,
            "SIMILARITY_SCORE": similarity_score
        }
        exists = job_similarity_report_exists(job1_id, job2_id, session)

        if exists:
            statement = update(models.t_JOB_SIMILARITY_REPORTS).where(
                ((models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job1_id) &
                 (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job2_id)) |
                (models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job2_id) &
                (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job1_id)
            ).values(similarity_report)

        else:
            statement = insert(
                models.t_JOB_SIMILARITY_REPORTS).values(similarity_report)

        session.execute(statement)

        return get_json("success")
    except Exception as e:
        raise HTTPException(400, f"Error in adding job similarity report: {e}")

# Add sector similarity report to the database
# if the report already exists, update the similarity score
# else, add a new report in the report table
def add_sector_similarity_report(sector1_id: int, sector2_id: int, similarity_score: float, session: Session):
    try:
        similarity_report = {
            "SECTOR_1_ID": sector1_id,
            "SECTOR_2_ID": sector2_id,
            "SIMILARITY_SCORE": similarity_score
        }
        exists = sector_similarity_report_exists(
            sector1_id, sector2_id, session)

        if exists:
            statement = update(models.t_SECTOR_SIMILARITY_REPORTS).where(
                ((models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector1_id) &
                 (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector2_id)) |
                (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector2_id) &
                (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector1_id)
            ).values(similarity_report)

        else:
            statement = insert(
                models.t_SECTOR_SIMILARITY_REPORTS).values(similarity_report)

        session.execute(statement)

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in adding sector similarity report: {e}")

# Add subsector similarity report to the database
# if the report already exists, update the similarity score
# else, add a new report in the report table
def add_subsector_similarity_report(subsector1_id: int, subsector2_id: int, similarity_score: float, session: Session):
    try:
        similarity_report = {
            "SUBSECTOR_1_ID": subsector1_id,
            "SUBSECTOR_2_ID": subsector2_id,
            "SIMILARITY_SCORE": similarity_score
        }
        exists = subsector_similarity_report_exists(
            subsector1_id, subsector2_id, session)

        if exists:
            statement = update(models.t_SUBSECTOR_SIMILARITY_REPORTS).where(
                ((models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == subsector1_id) &
                 (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == subsector2_id)) |
                (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == subsector2_id) &
                (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == subsector1_id)
            ).values(similarity_report)

        else:
            statement = insert(
                models.t_SUBSECTOR_SIMILARITY_REPORTS).values(similarity_report)

        session.execute(statement)

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in adding subsector similarity report: {e}")

# Add family similarity report to the database
# if the report already exists, update the similarity score
# else, add a new report in the report table
def add_family_similarity_report(family1_id: int, family2_id: int, similarity_score: float, session: Session):
    try:
        similarity_report = {
            "FAMILY_1_ID": family1_id,
            "FAMILY_2_ID": family2_id,
            "SIMILARITY_SCORE": similarity_score
        }
        exists = family_similarity_report_exists(
            family1_id, family2_id, session)

        if exists:
            statement = update(models.t_FAMILY_SIMILARITY_REPORTS).where(
                ((models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == family1_id) &
                 (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == family2_id)) |
                (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == family2_id) &
                (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == family1_id)
            ).values(similarity_report)

        else:
            statement = insert(
                models.t_FAMILY_SIMILARITY_REPORTS).values(similarity_report)

        session.execute(statement)

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in adding family similarity report: {e}")

# Add functional area similarity report to the database
# if the report already exists, update the similarity score
# else, add a new report in the report table
def add_functional_area_similarity_report(functional_area1_id: int, functional_area2_id: int, similarity_score: float, session: Session):
    try:
        similarity_report = {
            "FUNCTIONAL_AREA_1_ID": functional_area1_id,
            "FUNCTIONAL_AREA_2_ID": functional_area2_id,
            "SIMILARITY_SCORE": similarity_score
        }
        exists = functional_area_similarity_report_exists(
            functional_area1_id, functional_area2_id, session)

        if exists:
            statement = update(models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS).where(
                ((models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == functional_area1_id) &
                 (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID == functional_area2_id)) |
                (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == functional_area2_id) &
                (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID ==
                 functional_area1_id)
            ).values(similarity_report)

        else:
            statement = insert(
                models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS).values(similarity_report)

        session.execute(statement)

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in adding functional area similarity report: {e}")

# Check if a specific job similarity report exists in the database based on the job IDs
def job_similarity_report_exists(job1_id: int, job2_id: int, session: Session):
    try:
        statement = select(models.t_JOB_SIMILARITY_REPORTS).where(
            ((models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job1_id) &
             (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job2_id)) |
            (models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job2_id) &
            (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job1_id)
        )

        exists = session.execute(statement).all()
        if len(exists) > 0:
            return True
        return False
    except Exception as e:
        raise HTTPException(
            400, f"Error in checking if job similarity report exists: {e}")

# Check if a specific sector similarity report exists in the database based on the sector IDs
def sector_similarity_report_exists(sector1_id: int, sector2_id: int, session: Session):
    try:
        statement = select(models.t_SECTOR_SIMILARITY_REPORTS).where(
            ((models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector1_id) &
             (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector2_id)) |
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector2_id) &
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector1_id)
        )

        exists = session.execute(statement).all()
        if len(exists) > 0:
            return True
        return False
    except Exception as e:
        raise HTTPException(
            400, f"Error in checking if sector similarity report exists: {e}")

# Check if a specific subsector similarity report exists in the database based on the subsector IDs
def subsector_similarity_report_exists(subsector1_id: int, subsector2_id: int, session: Session):
    try:
        statement = select(models.t_SUBSECTOR_SIMILARITY_REPORTS).where(
            ((models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == subsector1_id) &
             (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == subsector2_id)) |
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == subsector2_id) &
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == subsector1_id)
        )

        exists = session.execute(statement).all()
        if len(exists) > 0:
            return True
        return False
    except Exception as e:
        raise HTTPException(
            400, f"Error in checking if subsector similarity report exists: {e}")

# Check if a specific family similarity report exists in the database based on the family IDs
def family_similarity_report_exists(family1_id: int, family2_id: int, session: Session):
    try:
        statement = select(models.t_FAMILY_SIMILARITY_REPORTS).where(
            ((models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == family1_id) &
             (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == family2_id)) |
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == family2_id) &
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == family1_id)
        )

        exists = session.execute(statement).all()
        if len(exists) > 0:
            return True
        return False
    except Exception as e:
        raise HTTPException(
            400, f"Error in checking if family similarity report exists: {e}")

# Check if a specific functional area similarity report exists in the database based on the functional area IDs
def functional_area_similarity_report_exists(functional_area1_id: int, functional_area2_id: int, session: Session):
    try:
        statement = select(models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS).where(
            ((models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == functional_area1_id) &
             (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID == functional_area2_id)) |
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == functional_area2_id) &
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID ==
             functional_area1_id)
        )

        exists = session.execute(statement).all()
        if len(exists) > 0:
            return True
        return False
    except Exception as e:
        raise HTTPException(
            400, f"Error in checking if functional area similarity report exists: {e}")

# Update the job similarity score in the database based on the job ID
def update_job_similarity_score_db(job_id: int, session: Session):
    try:
        jr_1 = aliased(models.JOBROLE)
        jr_2 = aliased(models.JOBROLE)
        if job_exists_by_id(job_id) == 0:
            return
        approved = is_approved(job_id, session)
        if approved is None:
            return
        # print('approved: ', approved)
        if (approved):
            # print('in approved')
            max_score_statement = select(func.max(models.t_JOB_SIMILARITY_REPORTS.c.SIMILARITY_SCORE).label('SIMILARITY_SCORE')).\
                select_from(models.t_JOB_SIMILARITY_REPORTS).\
                join(jr_1, jr_1.JOB_ID == models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID, isouter=True).\
                join(jr_2, jr_2.JOB_ID == models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID, isouter=True).\
                where(
                (models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job_id) |
                (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job_id),
                (jr_1.APPROVAL_STATUS + jr_2.APPROVAL_STATUS > 1)
            )
        elif (not approved):
            # print('in NOT approved')
            max_score_statement = select(func.max(models.t_JOB_SIMILARITY_REPORTS.c.SIMILARITY_SCORE).label('SIMILARITY_SCORE')).\
                select_from(models.t_JOB_SIMILARITY_REPORTS).\
                join(jr_1, jr_1.JOB_ID == models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID, isouter=True).\
                join(jr_2, jr_2.JOB_ID == models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID, isouter=True).\
                where(
                (models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job_id) |
                (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job_id),
                (jr_1.APPROVAL_STATUS + jr_2.APPROVAL_STATUS > 0)
            )

        similarity_score = session.execute(max_score_statement).scalar()
        # print('max score = ', similarity_score)

        # Create the select statement
        most_similar_job_statement = select(
            models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID,
            models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID
        ).where(
            (models.t_JOB_SIMILARITY_REPORTS.c.JOB_1_ID == job_id) |
            (models.t_JOB_SIMILARITY_REPORTS.c.JOB_2_ID == job_id),
            func.round(models.t_JOB_SIMILARITY_REPORTS.c.SIMILARITY_SCORE,
                       4) == func.round(similarity_score, 4)
        )

        # Execute the query
        most_similar_pair = session.execute(most_similar_job_statement).all()

        # Extract the ID that is not equal to job_id
        job = most_similar_pair[0]
        if job.JOB_1_ID != job_id:
            most_similar_job_id = job.JOB_1_ID
        elif job.JOB_2_ID != job_id:
            most_similar_job_id = job.JOB_2_ID

        similarity_report = {
            "SIMILARITY_SCORE": similarity_score,
            "MOST_SIMILAR_JOB": most_similar_job_id
        }

        update_statement = update(models.JOBROLE).where(
            models.JOBROLE.JOB_ID == job_id
        ).values(similarity_report)

        session.execute(update_statement)
        session.commit()

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in updating job similarity score in DB: {e}")

# Update the sector similarity score in the database based on the sector ID
def update_sector_similarity_score_db(sector_id: int, session: Session):
    try:
        if sector_exists_by_id(sector_id) == 0:
            return
        max_statement = select(func.max(models.t_SECTOR_SIMILARITY_REPORTS.c.SIMILARITY_SCORE).label('SIMILARITY_SCORE')).\
            select_from(models.t_SECTOR_SIMILARITY_REPORTS).\
            where(
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector_id) |
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector_id)
        )

        similarity_score = session.execute(max_statement).scalar()

        # Create the select statement
        most_similar_sector_statement = select(
            models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID,
            models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID
        ).where(
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_1_ID == sector_id) |
            (models.t_SECTOR_SIMILARITY_REPORTS.c.SECTOR_2_ID == sector_id),
            func.round(models.t_SECTOR_SIMILARITY_REPORTS.c.SIMILARITY_SCORE,
                       4) == func.round(similarity_score, 4)
        )

        # Execute the query
        most_similar_pair = session.execute(
            most_similar_sector_statement).all()

        # Extract the ID that is not equal to sector_id
        sector = most_similar_pair[0]
        if sector.SECTOR_1_ID != sector_id:
            most_similar_sector_id = sector.SECTOR_1_ID
        elif sector.SECTOR_2_ID != sector_id:
            most_similar_sector_id = sector.SECTOR_2_ID

        similarity_report = {
            "SIMILARITY_SCORE": similarity_score,
            "MOST_SIMILAR_SECTOR": most_similar_sector_id
        }

        update_statement = update(models.SECTOR).where(
            models.SECTOR.SECTOR_ID == sector_id
        ).values(similarity_report)

        session.execute(update_statement)
        session.commit()

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in updating sector similarity score in DB: {e}")

# Update the subsector similarity score in the database based on the subsector ID
def update_subsector_similarity_score_db(subsector_id: int, session: Session):
    try:
        if subsector_exists_by_id(subsector_id) == 0:
            return
        max_statement = select(func.max(models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SIMILARITY_SCORE).label('SIMILARITY_SCORE')).\
            select_from(models.t_SUBSECTOR_SIMILARITY_REPORTS).\
            where(
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == subsector_id) |
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == subsector_id)
        )

        similarity_score = session.execute(max_statement).scalar()

        # Create the select statement
        most_similar_subsector_statement = select(
            models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID,
            models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID
        ).where(
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_1_ID == subsector_id) |
            (models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SUBSECTOR_2_ID == subsector_id),
            func.round(models.t_SUBSECTOR_SIMILARITY_REPORTS.c.SIMILARITY_SCORE,
                       4) == func.round(similarity_score, 4)
        )

        # Execute the query
        most_similar_pair = session.execute(
            most_similar_subsector_statement).all()

        # Extract the ID that is not equal to subsector_id
        subsector = most_similar_pair[0]
        if subsector.SUBSECTOR_1_ID != subsector_id:
            most_similar_subsector_id = subsector.SUBSECTOR_1_ID
        elif subsector.SUBSECTOR_2_ID != subsector_id:
            most_similar_subsector_id = subsector.SUBSECTOR_2_ID

        similarity_report = {
            "SIMILARITY_SCORE": similarity_score,
            "MOST_SIMILAR_SUBSECTOR": most_similar_subsector_id
        }

        update_statement = update(models.SUBSECTOR).where(
            models.SUBSECTOR.SUBSECTOR_ID == subsector_id
        ).values(similarity_report)

        session.execute(update_statement)
        session.commit()

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in updating subsector similarity score in DB: {e}")

# Update the family similarity score in the database based on the family ID
def update_family_similarity_score_db(family_id: int, session: Session):
    try:
        if family_exists_by_id(family_id) == 0:
            return
        max_statement = select(func.max(models.t_FAMILY_SIMILARITY_REPORTS.c.SIMILARITY_SCORE).label('SIMILARITY_SCORE')).\
            select_from(models.t_FAMILY_SIMILARITY_REPORTS).\
            where(
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == family_id) |
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == family_id)
        )

        similarity_score = session.execute(max_statement).scalar()

        # Create the select statement
        most_similar_family_statement = select(
            models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID,
            models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID
        ).where(
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_1_ID == family_id) |
            (models.t_FAMILY_SIMILARITY_REPORTS.c.FAMILY_2_ID == family_id),
            func.round(models.t_FAMILY_SIMILARITY_REPORTS.c.SIMILARITY_SCORE,
                       4) == func.round(similarity_score, 4)
        )

        # Execute the query
        most_similar_pair = session.execute(
            most_similar_family_statement).all()

        # Extract the ID that is not equal to family_id
        family = most_similar_pair[0]
        if family.FAMILY_1_ID != family_id:
            most_similar_family_id = family.FAMILY_1_ID
        elif family.FAMILY_2_ID != family_id:
            most_similar_family_id = family.FAMILY_2_ID

        similarity_report = {
            "SIMILARITY_SCORE": similarity_score,
            "MOST_SIMILAR_FAMILY": most_similar_family_id
        }

        update_statement = update(models.JOBFAMILY).where(
            models.JOBFAMILY.JOB_FAM_ID == family_id
        ).values(similarity_report)

        session.execute(update_statement)
        session.commit()

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in updating family similarity score in DB: {e}")

# Update the functional area similarity score in the database based on the functional area ID
def update_functional_area_similarity_score_db(functional_area_id: int, session: Session):
    try:
        if functional_area_exists_by_id(functional_area_id) == 0:
            return
        max_statement = select(func.max(models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.SIMILARITY_SCORE).label('SIMILARITY_SCORE')).\
            select_from(models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS).\
            where(
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == functional_area_id) |
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID ==
             functional_area_id)
        )

        similarity_score = session.execute(max_statement).scalar()

        # Create the select statement
        most_similar_functional_area_statement = select(
            models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID,
            models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID
        ).where(
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_1_ID == functional_area_id) |
            (models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.FUNCTIONAL_AREA_2_ID ==
             functional_area_id),
            func.round(models.t_FUNCTIONAL_AREA_SIMILARITY_REPORTS.c.SIMILARITY_SCORE,
                       4) == func.round(similarity_score, 4)
        )

        # Execute the query
        most_similar_pair = session.execute(
            most_similar_functional_area_statement).all()

        # Extract the ID that is not equal to functional_area_id
        functional_area = most_similar_pair[0]
        if functional_area.FUNCTIONAL_AREA_1_ID != functional_area_id:
            most_similar_functional_area_id = functional_area.FUNCTIONAL_AREA_1_ID
        elif functional_area.FUNCTIONAL_AREA_2_ID != functional_area_id:
            most_similar_functional_area_id = functional_area.FUNCTIONAL_AREA_2_ID

        similarity_report = {
            "SIMILARITY_SCORE": similarity_score,
            "MOST_SIMILAR_FUNCTIONAL_AREA": most_similar_functional_area_id
        }

        update_statement = update(models.FUNCTIONALAREA).where(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == functional_area_id
        ).values(similarity_report)

        session.execute(update_statement)
        session.commit()

        return get_json("success")
    except Exception as e:
        raise HTTPException(
            400, f"Error in updating functional area similarity score in DB: {e}")

# Check if a job role is approved based on the job ID
def is_approved(job_id: int, session: Session):
    try:
        job = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_ID == job_id).first()
        if job is None:
            return None
        return job.APPROVAL_STATUS
    
    except Exception as e:
        raise HTTPException(400, f"Error in checking if job is approved: {e}")

# Check if a job role is exists based on the job name
def job_exists(job_name: str):
    session = get_session()
    try:
        matches = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_TITLE == job_name).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in checking if job exists: {e}")
    finally:
        session.close()

# Check if a sector is exists based on the sector name
def sector_exists(sector_name: str):
    session = get_session()
    try:
        matches = session.query(models.SECTOR).filter(
            models.SECTOR.SECTOR_NAME == sector_name).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in checking if sector exists: {e}")
    finally:
        session.close()

# Check if a subsector is exists based on the subsector name
def subsector_exists(subsector_name: str):
    session = get_session()
    try:
        matches = session.query(models.SUBSECTOR).filter(
            models.SUBSECTOR.SUBSECTOR_NAME == subsector_name).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in checking if subsector exists: {e}")
    finally:
        session.close()

# Check if a family is exists based on the family name
def family_exists(family_name: str):
    session = get_session()
    try:
        matches = session.query(models.JOBFAMILY).filter(
            models.JOBFAMILY.JOB_FAM_NAME == family_name).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in checking if job family exists: {e}")
    finally:
        session.close()

# Check if a functional area is exists based on the functional area name
def functional_area_exists(functional_area_name: str):
    session = get_session()
    try:
        matches = session.query(models.FUNCTIONALAREA).filter(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME == functional_area_name).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in checking if functional area exists: {e}")
    finally:
        session.close()

# Check if a job role is exists based on the job ID
def job_exists_by_id(job_id: int):
    session = get_session()
    try:
        matches = session.query(models.JOBROLE).filter(
            models.JOBROLE.JOB_ID == job_id).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in checking if job exists: {e}")
    finally:
        session.close()

# Check if a sector is exists based on the sector ID
def sector_exists_by_id(sector_id: int):
    session = get_session()
    try:
        matches = session.query(models.SECTOR).filter(
            models.SECTOR.SECTOR_ID == sector_id).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in checking if sector exists: {e}")
    finally:
        session.close()

# Check if a subsector is exists based on the subsector ID
def subsector_exists_by_id(subsector_id: int):
    session = get_session()
    try:
        matches = session.query(models.SUBSECTOR).filter(
            models.SUBSECTOR.SUBSECTOR_ID == subsector_id).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in checking if subsector exists: {e}")
    finally:
        session.close()

# Check if a family is exists based on the family ID
def family_exists_by_id(family_id: int):
    session = get_session()
    try:
        matches = session.query(models.JOBFAMILY).filter(
            models.JOBFAMILY.JOB_FAM_ID == family_id).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in checking if job family exists: {e}")
    finally:
        session.close()

# Check if a functional area is exists based on the functional area ID
def functional_area_exists_by_id(functiona_area_id: int):
    session = get_session()
    try:
        matches = session.query(models.FUNCTIONALAREA).filter(
            models.FUNCTIONALAREA.JOB_FUNC_AREA_ID == functiona_area_id).all()
        return len(matches)
    except Exception as e:
        session.rollback()
        raise HTTPException(
            400, f"Error in checking if functional area exists: {e}")
    finally:
        session.close()

# Approve a job role based on the job ID
def approve_job(job_model: models.JOBROLE, session: Session):
    try:
        if (job_model.APPROVAL_STATUS):
            return get_json("ALREADY_APPROVED")

        update_value = {
            "APPROVAL_STATUS": 1
        }
        statement = update(models.JOBROLE).where(
            models.JOBROLE.JOB_ID == job_model.JOB_ID).values(update_value)
        session.execute(statement)

        return_statement = job_model.JOB_TITLE + " has been approved."

        return get_json(return_statement)
    except Exception as e:
        raise HTTPException(400, f"Error in approving job: {e}")
