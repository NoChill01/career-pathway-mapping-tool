

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
import time

from app.core.main import app
from app.core.models import Base   

# Admin Tests

def test_get_all_func_areas_admin(admin_client):

    response = admin_client.get("/api/func_area/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 13

def test_get_all_func_areas_user(explorer_client):

    response = explorer_client.get("/api/func_area/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 13

def test_post_new_func_area_admin_no_mapping(admin_client):

    response = admin_client.post("/api/func_area/", json={"JOB_FUNC_AREA_NAME": "FuncArea No Mapping", "JOB_FUNC_AREA_DESC": "Func area description", "JOBFAM": [], "JOB_ROLES": []}, params={"multithread": False})
    print(response.json())  # Print the response content for debugging
    assert response.status_code == 200
    data = response.json()
    time.sleep(12)

    response = admin_client.get("/api/func_area/")
    data = response.json()
    func_areas_names = [func_area["JOB_FUNC_AREA_NAME"] for func_area in data]
    assert ("FuncArea No Mapping" in func_areas_names)

def test_post_new_func_area_admin_correct_mapping(admin_client):

    response = admin_client.post("/api/func_area/", json={"JOB_FUNC_AREA_NAME": "FuncArea Correct Mapping", "JOB_FUNC_AREA_DESC": "Func area description", "JOBFAM": ["Stakeholder Relations"], "JOB_ROLES": ["Agile Project Manager"]}, params={"multithread": False})
    print(response.json())  # Print the response content for debugging
    assert response.status_code == 200
    data = response.json()
    time.sleep(12)

    response = admin_client.get("/api/func_area/")
    data = response.json()
    func_areas_names = [func_area["JOB_FUNC_AREA_NAME"] for func_area in data]
    assert ("FuncArea Correct Mapping" in func_areas_names)


def test_post_new_func_area_user(explorer_client):

    response = explorer_client.post("/api/func_area/", json={"JOB_FUNC_AREA_NAME": "Func Area add by user", "JOB_FUNC_AREA_DESC": "Func area description", "JOBFAM": [], "JOB_ROLES": []}, params={"multithread": False})
    print(response.json())  # Print the response content for debugging
    assert response.status_code == 401
    data = response.json()

def test_delete_func_area_delete_admin(admin_client):

    # response = admin_client.post("/api/func_area/", json={"JOB_FUNC_AREA_NAME": "Func Area delete by admin", "JOB_FUNC_AREA_DESC": "Func area description to delete by admin", "JOBFAM": [], "JOB_ROLES": []}, params={"multithread": False})
    response = admin_client.get("/api/func_area/view/")
    data = response.json()
    new_id = data[0]["ID"]
    time.sleep(12)

    response = admin_client.delete(f"/api/func_area/{new_id}")
    assert response.status_code == 200


def test_delete_func_area_delete_user(admin_client, explorer_client):

    response = admin_client.get("/api/func_area/view/")
    data = response.json()
    new_id = data[0]["ID"]
    time.sleep(12)

    response = explorer_client.delete(f"/api/func_area/{new_id}")
    assert response.status_code == 401

