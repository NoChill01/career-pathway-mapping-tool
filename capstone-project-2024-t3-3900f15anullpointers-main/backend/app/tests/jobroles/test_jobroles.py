
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


import pytest

from typing import Union

import time



#Admin Tests

def test_get_all_jobroles(admin_client):
        
        response = admin_client.get("/api/jobroles/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 73



@pytest.mark.parametrize(
    "data, expected_status_code",
    [
                ({"JOB_TITLE": "New job 1", "JOB_DESC": "New description", "SECTORS": ["Built Environment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
           "FAMILIES":["Stakeholder Relations","Social Impact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 0}, 200),

                ({"JOB_TITLE": "New job 2", "JOB_DESC": "New description", "SECTORS": ["Built Environment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
        "FAMILIES":["Stakeholder Relations","Social Impact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 0}, 200),

                 ({"JOB_TITLE": "New job 3", "JOB_DESC": "New description", "SECTORS": [],"SUBSECTORS": [], "FUNCTIONAL_AREAS":[], \
           "FAMILIES":[], "JOB_KEYWORDS":"", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": [], "RELATED_TECH_TOOLS":"", "POTENTIAL_TRANSITION_ROLES": "", "POTENTIAL_TRANSITION_JOBS": [],\
                        "REQUIRED_RESKILL_UPSKILL":"" , "APPROVAL_STATUS": 0}, 200)
                
    ]
    )



def test_post_valid_jobrole_admin(admin_client, data: Union[dict, str], expected_status_code):

    response = admin_client.post("/api/jobroles/", json=data, params={"multithread": False})
    assert response.status_code == expected_status_code

    time.sleep(12)

    response = admin_client.get("/api/jobroles/view/False")

    job = [job_role for job_role in response.json() if job_role["Job_Title"] == data["JOB_TITLE"]][0]
    
    if job:
        assert job["Job_Title"] == data["JOB_TITLE"]
        assert job["Job_Description"] == data["JOB_DESC"]

        for sector in data["SECTORS"]:
              assert sector in job["Sectors"]

        for subsector in data["SUBSECTORS"]:
              assert subsector in job["Sub_Sectors"]
        
        for functional_area in data["FUNCTIONAL_AREAS"]:
              assert functional_area in job["Functional_Areas"]
        
        for family in data["FAMILIES"]:
              assert family in job["Job_Family"]

        assert job["Keywords"] == data["JOB_KEYWORDS"]
        assert job["Job_Type"] == data["JOB_TYPE"]
        assert job["Demand_Status"] == data["JOB_DEMAND"]

        for skill in data["SKILLS"]:
              assert skill in job["Skills_And_Competencies"]

        assert job["Related_Technologies_And_Tools"] == data["RELATED_TECH_TOOLS"]

        assert job["Potential_Transition_Roles"] == data["POTENTIAL_TRANSITION_ROLES"]

        for job_role in data["POTENTIAL_TRANSITION_JOBS"]:
              assert job_role in job["Potential_Transition_Roles_LINK"]
        
        
        assert job["Reskilling_Upskilling"] == data["REQUIRED_RESKILL_UPSKILL"]
        
    else:
        assert False




@pytest.mark.parametrize(
    "data",
    [
                ({"JOB_TITLE": "New job 1", "JOB_DESC": "New description", "SECTORS": ["Built Envirewonment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
           "FAMILIES":["Stakeholder Relations","Social Impact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 0}),

                ({"JOB_TITLE": "New job 2", "JOB_DESC": "New description", "SECTORS": ["Built Environment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
        "FAMILIES":["Stakeholder Relations","Social fweImpact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 0}),

                 ({"JOB_TITLE": "New job 3", "JOB_DESC": "New description", "SECTORS": [],"SUBSECTORS": [], "FUNCTIONAL_AREAS":[], \
           "FAMILIES":[], "JOB_KEYWORDS":"", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declfeining Demand", \
                "SKILLS": [], "RELATED_TECH_TOOLS":"", "POTENTIAL_TRANSITION_ROLES": "", "POTENTIAL_TRANSITION_JOBS": [],\
                        "REQUIRED_RESKILL_UPSKILL":"" , "APPROVAL_STATUS": 0})
                
    ]
    )


def test_post_invalid_jobrole_admin(admin_client, data: Union[dict]):

    response = admin_client.post("/api/jobroles/", json=data, params={"multithread": False})

    time.sleep(3)

    response = admin_client.get("/api/jobroles/view/False")

    assert [job_role for job_role in response.json() if job_role["Job_Title"] == data["JOB_TITLE"]] == []




def test_delete_jobrole_admin(admin_client):

        response = admin_client.delete(f"/api/jobroles/{10}")
        assert response.status_code == 200

        time.sleep(12)

        response = admin_client.get("/api/jobroles/view/True")

        job = [job_role for job_role in response.json() if job_role["ID"] == 10]

        assert not job






@pytest.mark.parametrize(
    "data",
    [
                ({"JOB_TITLE": "Update job 1", "JOB_DESC": "Update description", "SECTORS": ["Built Environment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
           "FAMILIES":["Stakeholder Relations","Social Impact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 1}),

                ({"JOB_TITLE": "Update job 2", "JOB_DESC": "Update description", "SECTORS": ["Built Environment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
        "FAMILIES":["Stakeholder Relations","Social Impact Assessment"], "JOB_KEYWORDS":"no ewfwegkey", "JOB_TYPE":"Existing", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "noregrvr roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"nofewfrgrwqne" , "APPROVAL_STATUS": 1}),

                 ({"JOB_TITLE": "Update job 3", "JOB_DESC": "Update description", "SECTORS": [],"SUBSECTORS": [], "FUNCTIONAL_AREAS":[], \
           "FAMILIES":[], "JOB_KEYWORDS":"", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": [], "RELATED_TECH_TOOLS":"", "POTENTIAL_TRANSITION_ROLES": "", "POTENTIAL_TRANSITION_JOBS": [],\
                        "REQUIRED_RESKILL_UPSKILL":"" , "APPROVAL_STATUS": 1})
                
    ]
    )

def test_put_jobrole_admin(admin_client, data: Union[dict]):
                

                response = admin_client.get("/api/jobroles/")

                job_role_id = response.json()[0]["JOB_ID"]

                print(job_role_id)

                response = admin_client.put(f"/api/jobroles/{job_role_id}", json=data, params={"multithread": False})
                assert response.status_code == 200
        
                time.sleep(12)
        
                response = admin_client.get("/api/jobroles/view/True")

                job = [job_role for job_role in response.json() if job_role["Job_Title"] == data["JOB_TITLE"]][0]

                if job:
                        assert job["Job_Title"] == data["JOB_TITLE"]
                        assert job["Job_Description"] == data["JOB_DESC"]

                        for sector in data["SECTORS"]:
                                assert sector in job["Sectors"]

                        for subsector in data["SUBSECTORS"]:
                                assert subsector in job["Sub_Sectors"]
                        
                        for functional_area in data["FUNCTIONAL_AREAS"]:
                                assert functional_area in job["Functional_Areas"]
                        
                        for family in data["FAMILIES"]:
                                assert family in job["Job_Family"]

                        assert job["Keywords"] == data["JOB_KEYWORDS"]
                        assert job["Job_Type"] == data["JOB_TYPE"]
                        assert job["Demand_Status"] == data["JOB_DEMAND"]

                        for skill in data["SKILLS"]:
                                assert skill in job["Skills_And_Competencies"]

                        assert job["Related_Technologies_And_Tools"] == data["RELATED_TECH_TOOLS"]

                        assert job["Potential_Transition_Roles"] == data["POTENTIAL_TRANSITION_ROLES"]                        
                        
                        assert job["Reskilling_Upskilling"] == data["REQUIRED_RESKILL_UPSKILL"]

                else:
                        assert False
                
      



@pytest.mark.parametrize(
    "data",
    [
                ({"JOB_TITLE": "Update job 1", "JOB_DESC": "Update description", "SECTORS": ["Built Envirewonment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
           "FAMILIES":["Stakeholder Relations","Social Impact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 0}),

                ({"JOB_TITLE": "Update job 2", "JOB_DESC": "Update description", "SECTORS": ["Built Environment","Community and Stakeholder Engagement"],"SUBSECTORS": ["Environmental Law","Industrial Energy Efficiency - Implement"], "FUNCTIONAL_AREAS":["Engineering","Science and Research"], \
        "FAMILIES":["Stakeholder Relations","Social fweImpact Assessment"], "JOB_KEYWORDS":"no key", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declining Demand", \
                "SKILLS": ["Adaptability","Communication"], "RELATED_TECH_TOOLS":"no tech tools", "POTENTIAL_TRANSITION_ROLES": "no roles", "POTENTIAL_TRANSITION_JOBS": ["Agile Project Manager", "Civil Engineer"],\
                        "REQUIRED_RESKILL_UPSKILL":"none" , "APPROVAL_STATUS": 0}),

                 ({"JOB_TITLE": "Update job 3", "JOB_DESC": "Update description", "SECTORS": [],"SUBSECTORS": [], "FUNCTIONAL_AREAS":[], \
           "FAMILIES":[], "JOB_KEYWORDS":"", "JOB_TYPE":"Emerging", "JOB_DEMAND":"Declfeining Demand", \
                "SKILLS": [], "RELATED_TECH_TOOLS":"", "POTENTIAL_TRANSITION_ROLES": "", "POTENTIAL_TRANSITION_JOBS": [],\
                        "REQUIRED_RESKILL_UPSKILL":"" , "APPROVAL_STATUS": 0})
                
    ]
    )


def test_put_invalid_jobrole_admin(admin_client, data: Union[dict]):
    
    response = admin_client.get("/api/jobroles/")
    
    job_role_id = response.json()[0]["JOB_ID"]

    response = admin_client.put(f"/api/jobroles/{job_role_id}", json=data, params={"multithread": False})

    time.sleep(3)

    response = admin_client.get("/api/jobroles/view/False")

    assert [job_role for job_role in response.json() if job_role["Job_Title"] == data["JOB_TITLE"]] == []


#Explorer Tests


def test_post_new_jobrole_explorer(explorer_client):

        response = explorer_client.post("/api/jobroles/", json={"JOB_TITLE": "New Job Role"})
        assert response.status_code == 401

def test_delete_jobrole_explorer(explorer_client, admin_client):

        response = explorer_client.delete(f"/api/jobroles/{10}")
        assert response.status_code == 401

    
def test_put_jobrole_explorer(explorer_client):
        
        response = explorer_client.put("/api/jobroles/10", json={"JOB_TITLE": "Updated Job Role"})
        assert response.status_code == 401


