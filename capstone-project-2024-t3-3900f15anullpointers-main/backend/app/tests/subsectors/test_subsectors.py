

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


import pytest

from typing import Union

import time
# Admin Tests


@pytest.mark.parametrize(
    "data, expected_msg",
    [
        ({"SUBSECTOR_NAME": "New subector 1", "SUBSECTOR_DESC": "New description", "SECTOR": ["Built Environment","Community and Stakeholder Engagement"], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]}, "subsector posting task added to queue"),
        ({"SUBSECTOR_NAME": "New subector 2", "SUBSECTOR_DESC": "New description", "SECTOR": [], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]}, "subsector posting task added to queue"),
        ({"SUBSECTOR_NAME": "New subector 3", "SUBSECTOR_DESC": "New description", "SECTOR": [], "JOB_ROLES": []}, "subsector posting task added to queue"),

    ]

)

def test_post_new_valid_subsector_admin(admin_client, data: Union[dict, str], expected_msg):

    response = admin_client.post("/api/subsectors/", json=data, params={"multithread": False})

    assert response.json()["message"] == expected_msg

    time.sleep(3)

    response = admin_client.get(f"/api/subsectors/view/")

    subsector_view = response.json()

    new_subsector = [subsector for subsector in subsector_view if subsector["Name"] == data["SUBSECTOR_NAME"]][0]

    if new_subsector:
         
        assert new_subsector["Description"] == data["SUBSECTOR_DESC"]

        for sector in data["SECTOR"]:
            assert sector in new_subsector["Related_Sectors"]

        for job_role in data["JOB_ROLES"]:
            assert  job_role in new_subsector["Related_Job_Roles"]

    else:
        assert False


@pytest.mark.parametrize(
    "data",
    [
        ({"SUBSECTOR_NAME": "New subector 1", "SUBSECTOR_DESC": "New description", "SECTOR": ["erf"], "JOB_ROLES": []}),
        ({"SUBSECTOR_NAME": "New subector 2", "SUBSECTOR_DESC": "New description", "SECTOR": [], "JOB_ROLES": ["erf"]}),
        ({"SUBSECTOR_NAME": "New subector 3", "SUBSECTOR_DESC": "New description", "SECTOR": ["erf"], "JOB_ROLES": ["erf"]}),

        ({"SUBSECTOR_NAME": "New subector 1", "SUBSECTOR_DESC": "New description", "SECTOR": [""], "JOB_ROLES": [""]})

    ]

)

def test_post_invalid_subsector_admin(admin_client, data: Union[dict]):

    response = admin_client.post("/api/subsectors/", json=data, params={"multithread": False})

    response = admin_client.get("/api/subsectors/view/")

    subsector_view = response.json()

    assert data["SUBSECTOR_NAME"] not in [subsector["Name"] for subsector in subsector_view] 



def test_delete_valid_subsector_admin(admin_client):

        response = admin_client.get("/api/subsectors/view/")
        
        data = response.json()
        subsector_id = data[0]["ID"]
        subsector_name = data[0]["Name"]

        response = admin_client.delete(f"/api/subsectors/{subsector_id}")
        assert response.status_code == 200

        time.sleep(3)
    
        response = admin_client.get("/api/subsectors/")
        data = response.json()
        subsector_names = [subsector["SUBSECTOR_NAME"] for subsector in data]
        assert (subsector_name not in subsector_names)


def test_delete_invalid_subsector_admin(admin_client):

        response = admin_client.delete("/api/subsectors/1000")
        assert response.status_code == 400




def test_put_valid_subsector_admin(admin_client):

    response = admin_client.put("/api/subsectors/10", json={"SUBSECTOR_NAME": "Update subector 1", "SUBSECTOR_DESC": "New description", "SECTOR": ["Built Environment","Community and Stakeholder Engagement"], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]}, params={"multithread": False})
    assert response.status_code == 200

    time.sleep(3)

    response = admin_client.get("/api/subsectors/")
    data = response.json()
    subsector_name = [subsector["SUBSECTOR_NAME"] for subsector in data]
    assert ("Update subector 1" in subsector_name)



@pytest.mark.parametrize(
    "data",
    [
        ({"SUBSECTOR_NAME": "Update subector 7", "SUBSECTOR_DESC": "New description", "SECTOR": ["erf"], "JOB_ROLES": []}),
        ({"SUBSECTOR_NAME": "Update subector 8", "SUBSECTOR_DESC": "New description", "SECTOR": [], "JOB_ROLES": ["erf"]}),
        ({"SUBSECTOR_NAME": "Update subector 9", "SUBSECTOR_DESC": "New description", "SECTOR": ["erf"], "JOB_ROLES": ["erf"]}),


    ]

)

def test_put_invalid_subsector_admin(admin_client , data: Union[dict]):

    response = admin_client.put("/api/subsectors/10", json=data, params={"multithread": False})
    response = admin_client.get("/api/subsectors/view/")

    subsector_view = response.json()

    assert data["SUBSECTOR_NAME"] not in [subsector["Name"] for subsector in subsector_view] 


# Explorer Tests

def test_post_new_subsector_explorer(explorer_client):

    response = explorer_client.post("/api/subsectors/", json={"SUBSECTOR_NAME": "New subector", "SUBSECTOR_DESC": "New description", "SECTOR": ["Built Environment","Community and Stakeholder Engagement"], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]},\
                                     params={"multithread": False})
    assert response.status_code == 401

def test_delete_subsector_explorer(explorer_client):

    response = explorer_client.delete("/api/subsectors/10")
    assert response.status_code == 401

def test_put_subsector_explorer(explorer_client):

    response = explorer_client.put("/api/subsectors/10", json={"SUBSECTOR_NAME": "Update subector 1", "SUBSECTOR_DESC": "New description", "SECTOR": ["Built Environment","Community and Stakeholder Engagement"], "JOB_ROLES": ["Agile Project Manager","AI Engineer in Energy Systems"]},\
                                   params={"multithread": False})
    assert response.status_code == 401