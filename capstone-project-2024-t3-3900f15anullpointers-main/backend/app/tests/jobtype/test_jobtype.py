

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient


from app.core.main import app
from app.core.models import Base   

# Admin Tests

def test_get_all_job_types(admin_client):

    response = admin_client.get("/api/jobtype/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

def test_get_all_job_types_explorer(explorer_client):

    response = explorer_client.get("/api/jobtype/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

    
def test_post_new_job_type_admin(admin_client):

    response = admin_client.post("/api/jobtype/", json={"JOB_TYPE_DESC": "New Job Type"})
    assert response.status_code == 200
    data = response.json()

    response = admin_client.get("/api/jobtype/")
    data = response.json()
    job_type_descs = [job_type["Name"] for job_type in data]
    assert ("New Job Type" in job_type_descs)


def test_delete_job_type_delete_admin(admin_client):

    response = admin_client.post("/api/jobtype/", json={"JOB_TYPE_DESC": "Delete Job Type"})
    data = response.json()
    new_id = data["JOB_TYPE_ID"]

    response = admin_client.delete(f"/api/jobtype/{new_id}")
    assert response.status_code == 200

    response = admin_client.get("/api/jobtype/")
    data = response.json()
    job_type_descs = [job_type["Name"] for job_type in data]
    assert ("Delete Job Type" not in job_type_descs)



def test_delete_job_type_in_use_admin(admin_client):
    # try to delete in use job type
    response = admin_client.delete("/api/jobtype/1")
    assert response.status_code == 412



def test_put_job_type_admin(admin_client):

    response = admin_client.put("/api/jobtype/1", json={"JOB_TYPE_DESC": "Updated Job Type"})
    assert response.status_code == 200

    response = admin_client.get("/api/jobtype/")
    data = response.json()
    job_type_descs = [job_type["Name"] for job_type in data]
    assert ("Updated Job Type" in job_type_descs)


# Explorer Tests

def test_post_new_job_type_explorer(explorer_client):

    response = explorer_client.post("/api/jobtype/", json={"JOB_TYPE_DESC": "New Job Type Explorer"})
    assert response.status_code == 401

def test_delete_job_type_explorer(explorer_client, admin_client):

    response = admin_client.post("/api/jobtype/", json={"JOB_TYPE_DESC": "Delete Job Type Explorer"})
    data = response.json()
    new_id = data["JOB_TYPE_ID"]

    response = explorer_client.delete(f"/api/jobtype/{new_id}")
    assert response.status_code == 401

def test_put_job_type_explorer(explorer_client, admin_client):

    response = admin_client.post("/api/jobtype/", json={"JOB_TYPE_DESC": "Update Job Type Explorer"})
    data = response.json()
    new_id = data["JOB_TYPE_ID"]

    response = explorer_client.put(f"/api/jobtype/{new_id}", json={"JOB_TYPE_DESC": "Updated Job Type Explorer"})
    assert response.status_code == 401

