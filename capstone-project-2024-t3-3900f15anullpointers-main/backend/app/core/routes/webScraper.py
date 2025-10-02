import models
from db import get_session, get_engine
from utlis import get_json
import schemas
from typing import List
from crud import *

from sqlalchemy.sql import text

from fastapi import APIRouter, HTTPException

from webScraperSim import *
from .jobroles import *

import json


router = APIRouter()


############## POST ENDPOINTS ###########
is_complete = False
in_progress = False

run_refresh = False
couldnt_add = []

# runs the webscraper to retrieve job data, process it and update the similarities.
@router.post("/")
def post_new_webscraper(web_req: schemas.WebScraperRequest):
    global is_complete, couldnt_add, in_progress, run_refresh
    if in_progress:
        raise HTTPException(
            status_code=202, detail="Webscraper is still running")

    try:
        couldnt_add = []
        run_refresh = False

        # update similarity scores for pending jobs after web scraping is complete
        def update_pending_similarity():
            global is_complete, in_progress
            try:
                # result =
                update_pending_job_role_similarity()
                # print(result)
                # result_json = json.loads(result.body.decode("utf-8"))
                # print(result_json)
                # if result_json == "success":
                print('Sent')
                is_complete = True
                in_progress = False
            except Exception as e:
                raise HTTPException(
                    400, f"Error in updating web scraped similarities: {e}")

        # run the web scraper to fetch job data
        webscraped_jobs_list = web_scraper(
            num_pages=web_req.NUM_PAGES, threshold=web_req.SIMILARITY_THRESHOLD)

        # process each scraped job
        for job in webscraped_jobs_list:

            print(job)
            print(type(job))
            job_model = schemas.JobRoleBase.parse_raw(job)

            print(type(job_model))

            # adds the scraped job to the database if it doesnt already exist
            def post_scraped_job():
                global run_refresh
                try:
                    if job_exists(job_model.JOB_TITLE):
                        print("Job already exists")
                        couldnt_add.append({"Title": job_model.JOB_TITLE,
                                            "URL": job_model.JOB_DESC})
                    else:
                        run_refresh = True
                        post_new_jobrole(job_model, True)
                except Exception as e:
                    # couldnt_add.append({"Title": job_model.JOB_TITLE,
                    #                     "URL": job_model.JOB_DESC})
                    print('in the web scraper function: ', e)

            # run job posting in a thread
            web_scraper_thread = threading.Thread(target=post_scraped_job)
            web_scraper_thread.start()
            web_scraper_thread.join()

        # triggers similarity updates if required
        pending_similarity_thread = threading.Thread(
            target=update_pending_similarity)
        print('Refresh Status: ', run_refresh)
        if run_refresh:
            pending_similarity_thread.start()
        else:
            is_complete = True
            in_progress = False

        print('CHECK THIS FOR COULDNT ADD: ', couldnt_add)
        return json.dumps(couldnt_add)
    except Exception as e:
        print('in the pending similarity function: ', e)


@router.get("/check_status")
def check_status():
    global is_complete, couldnt_add
    # return 200 if the webscraper is done else return 102
    if is_complete:
        is_complete = False
        return {"couldnt_add": couldnt_add, "len": len(couldnt_add)}
    else:
        raise HTTPException(202, "Webscraper is still running")
