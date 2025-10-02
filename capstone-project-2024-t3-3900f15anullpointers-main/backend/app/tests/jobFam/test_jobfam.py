

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
import time

from app.core.main import app
from app.core.models import Base   

# Admin Tests

def test_get_all_job_families_admin(admin_client):

    response = admin_client.get("/api/jobfamily/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 58

def test_get_all_job_families_user(explorer_client):

    response = explorer_client.get("/api/jobfamily/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 58

def test_post_new_job_families_admin_no_mapping(admin_client):

    response = admin_client.post("/api/jobfamily/", json={"JOB_FAM_NAME": "jobfam No Mapping", "JOB_FAM_DESC": "jobfam description", "FUNCAREA": [], "JOB_ROLES": []}, params={"multithread": False})
    print(response.json())  # Print the response content for debugging
    assert response.status_code == 200
    data = response.json()
    time.sleep(12)

    response = admin_client.get("/api/jobfamily/")
    data = response.json()
    func_areas_names = [func_area["JOB_FAM_NAME"] for func_area in data]
    assert ("jobfam No Mapping" in func_areas_names)

def test_post_new_job_families_admin_correct_mapping(admin_client):

    response = admin_client.post("/api/jobfamily/", json={"JOB_FAM_NAME": "jobfam Correct Mapping", "JOB_FAM_DESC": "jobfam description", "FUNCAREA": ["Engineering"], "JOB_ROLES": ["Agile Project Manager"]}, params={"multithread": False})
    print(response.json())  # Print the response content for debugging
    assert response.status_code == 200
    data = response.json()
    time.sleep(12)

    response = admin_client.get("/api/jobfamily/")
    data = response.json()
    func_areas_names = [func_area["JOB_FAM_NAME"] for func_area in data]
    assert ("jobfam Correct Mapping" in func_areas_names)


def test_post_new_job_families_user(explorer_client):

    response = explorer_client.post("/api/jobfamily/", json={"JOB_FAM_NAME": "jobfam add by user", "JOB_FAM_DESC": "jobfam description", "FUNCAREA": [], "JOB_ROLES": []}, params={"multithread": False})
    print(response.json())  # Print the response content for debugging
    assert response.status_code == 401
    data = response.json()

def test_delete_job_families_delete_admin(admin_client):

    response = admin_client.get("/api/jobfamily/view/")
    data = response.json()
    new_id = data[0]["ID"]
    time.sleep(12)

    response = admin_client.delete(f"/api/jobfamily/{new_id}")
    assert response.status_code == 200


def test_delete_job_families_delete_user(admin_client, explorer_client):

    response = admin_client.get("/api/jobfamily/view/")
    data = response.json()
    new_id = data[0]["ID"]
    time.sleep(12)

    response = explorer_client.delete(f"/api/jobfamily/{new_id}")
    assert response.status_code == 401

