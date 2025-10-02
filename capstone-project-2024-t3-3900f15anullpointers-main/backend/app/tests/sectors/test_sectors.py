

from typing import Union
import pytest
import sys
import os
from crud import *
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import time
#Admin Tests

def test_get_all_sectors(admin_client):

    response = admin_client.get("/api/sectors/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 15


def test_get_all_sectors_explorer(explorer_client):

    response = explorer_client.get("/api/sectors/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 15


@pytest.mark.parametrize(
    "data, expected_msg",
    [
        ({"SECTOR_NAME": "New Sector 1", "SECTOR_DESC": "New description", "SUBSECTORS": [
         "Environmental Law", "Industrial Energy Efficiency - Implement"], "JOB_ROLES": ["Agile Project Manager", "AI Engineer in Energy Systems"]}, "sector posting task added to queue"),
        ({"SECTOR_NAME": "New Sector 2", "SECTOR_DESC": "New description", "SUBSECTORS": [
        ], "JOB_ROLES": ["Agile Project Manager", "AI Engineer in Energy Systems"]}, "sector posting task added to queue"),
        ({"SECTOR_NAME": "New Sector 3", "SECTOR_DESC": "New description",
         "SUBSECTORS": [], "JOB_ROLES": []}, "sector posting task added to queue")
    ]

)

def test_post_valid_new_sector_admin(admin_client, data: Union[dict, str], expected_msg):

    response = admin_client.post(
        "/api/sectors/", json=data, params={"multithread": False})
    
    assert response.json()["message"] == expected_msg

    time.sleep(3)

    response = admin_client.get(f"/api/sectors/view/")

    sector_view = response.json()


    new_sector = [sector for sector in sector_view if sector["Name"] == data["SECTOR_NAME"]][0]

    if new_sector:

        assert new_sector["Name"] == data["SECTOR_NAME"]
        assert new_sector["Description"] == data["SECTOR_DESC"]

        for subsector in data["SUBSECTORS"]:
            assert subsector in new_sector["Related_Sub_Sectors"]

        for job_role in data["JOB_ROLES"]:
            assert job_role in new_sector["Related_Job_Roles"]

    else:
       assert False



@pytest.mark.parametrize(
    "data",
    [
        ({"SECTOR_NAME": "New Sector 4", "SECTOR_DESC": "New description", "SUBSECTORS": [
         "Efre"], "JOB_ROLES": ["Agile Project Manager", "AI Engineer in Energy Systems"]}),
        ({"SECTOR_NAME": "New Sector 5", "SECTOR_DESC": "New description", "SUBSECTORS": [
         "Environmental Law", "Industrial Energy Efficiency - Implement"], "JOB_ROLES": ["rteg"]})
    ]

)

def test_post_invalid_new_sector_admin(admin_client, data: Union[dict]):

    response = admin_client.post(
        "/api/sectors/", json=data, params={"multithread": False})
    
    response = admin_client.get(f"/api/sectors/view/")

    sector_view = response.json()

    sector_names = [sector["Name"] for sector in sector_view]

    assert data["SECTOR_NAME"] not in sector_names



def test_delete_sector_admin(admin_client):

    response = admin_client.get("/api/sectors/view/")

    data = response.json()
    sector_id = data[0]["ID"]


    response = admin_client.delete(f"/api/sectors/{sector_id}")
    assert response.status_code == 200

    response = admin_client.get("/api/sectors/")
    data = response.json()
    sector_name = [sector["SECTOR_NAME"] for sector in data]
    assert (sector_name not in sector_name)


@pytest.mark.parametrize(
    "data, expected_msg",
    [
        ({"SECTOR_NAME": "Update Sector 1", "SECTOR_DESC": "New description", "SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]}, "sector update task added to queue"),
        ({"SECTOR_NAME": "Update Sector 2", "SECTOR_DESC": "New description", "SUBSECTORS": [], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]}, "sector update task added to queue"),
        ({"SECTOR_NAME": "Update Sector 3", "SECTOR_DESC": "New description", "SUBSECTORS": [], "JOB_ROLES": []}, "sector update task added to queue")
    ]

)

def test_put_valid_sector_admin(admin_client , data: Union[dict, str], expected_msg):

    response = admin_client.put("/api/sectors/5", json=data, params={"multithread": False})

    assert response.json()["message"] == expected_msg

    time.sleep(3)

    response = admin_client.get("/api/sectors/view/")

    sector_views = response.json()

    new_sector = [sector for sector in sector_views if sector["Name"] == data["SECTOR_NAME"]][0]

    if new_sector:

        assert new_sector["Name"] == data["SECTOR_NAME"]
        assert new_sector["Description"] == data["SECTOR_DESC"]

        for subsector in data["SUBSECTORS"]:
            assert subsector in new_sector["Related_Sub_Sectors"]

        for job_role in data["JOB_ROLES"]:
            assert job_role in new_sector["Related_Job_Roles"]

    else:
       assert False

# Explorer Tests

def test_post_new_sector_explorer(explorer_client):

    response = explorer_client.post("/api/sectors/", json={"SECTOR_NAME": "New Sector Explorer", "SECTOR_DESC": "New description Explorer", "SUBSECTORS": [
                                    "Environmental Law", "Industrial Energy Efficiency - Implement"], "JOB_ROLES": ["Agile Project Manager", "AI Engineer in Energy Systems"]})
    assert response.status_code == 401


def test_delete_sector_explorer(explorer_client):

    response = explorer_client.delete(f"/api/sectors/3")
    assert response.status_code == 401


def test_put_sector_explorer(explorer_client, admin_client):

    response = explorer_client.put("/api/sectors/1", json={"SECTOR_NAME": "Updated Sector", "SECTOR_DESC": "Updated description", "SUBSECTORS": [
                                   "Environmental Law", "Industrial Energy Efficiency - Implement"], "JOB_ROLES": ["Agile Project Manager", "AI Engineer in Energy Systems"]})
    assert response.status_code == 401
