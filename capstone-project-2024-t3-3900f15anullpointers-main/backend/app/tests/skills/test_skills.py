

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient

import pytest

from app.core.main import app
from app.core.models import Base   

# Admin Tests

def test_get_all_skills_admin(admin_client):

    response = admin_client.get("/api/skills/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 180

def test_get_all_skills_explorer(explorer_client):

    response = explorer_client.get("/api/skills/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 180


    
def test_post_new_skill_admin(admin_client):

    response = admin_client.post("/api/skills/", json={"SKILL_NAME": "New Skill", "SKILL_DESC": "New description"})
    assert response.status_code == 200
    data = response.json()

    response = admin_client.get("/api/skills/")
    data = response.json()
    skill_name = [skill["Name"] for skill in data]
    assert ("New Skill" in skill_name)


def test_delete_skill_admin(admin_client):

    response = admin_client.post("/api/skills/", json={"SKILL_NAME": "Delete Skill", "SKILL_DESC": "Delete description"})
    data = response.json()
    new_id = data["SKILL_ID"]

    response = admin_client.delete(f"/api/skills/{new_id}")
    assert response.status_code == 200

    response = admin_client.get("/api/skills/")
    data = response.json()
    skill_name = [skill["Name"] for skill in data]
    assert ("Delete Skill" not in skill_name)




def test_put_skill_admin(admin_client):

    response = admin_client.put("/api/skills/1", json= {"SKILL_NAME": "Updated Skill", "SKILL_DESC": "Updated description"})
    assert response.status_code == 200

    response = admin_client.get("/api/skills/")
    data = response.json()
    skill_descs = [skill["Name"] for skill in data]
    assert ("Updated Skill" in skill_descs)


# Explorer Tests

def test_post_new_skill_explorer(explorer_client):

    response = explorer_client.post("/api/skills/", json= {"SKILL_NAME": "New Skill Explorer", "SKILL_DESC": "New description Explorer"})
    assert response.status_code == 401

def test_delete_skill_explorer(explorer_client, admin_client):

    response = admin_client.post("/api/skills/", json={"SKILL_NAME": "New Skill Delete Explorer", "SKILL_DESC": "New description Delete Explorer"})
    data = response.json()
    new_id = data["SKILL_ID"]

    response = explorer_client.delete(f"/api/skills/{new_id}")
    assert response.status_code == 401

def test_put_skill_explorer(explorer_client, admin_client):

    response = explorer_client.put("/api/skills/1", json= {"SKILL_NAME": "Updated Skill", "SKILL_DESC": "Updated description"})

    assert response.status_code == 401

