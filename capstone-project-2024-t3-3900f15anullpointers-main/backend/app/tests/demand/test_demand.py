

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient


from app.core.main import app
from app.core.models import Base   


# Admin Tests

def test_demnand_get(admin_client: TestClient):

    # test demand get

    response = admin_client.get("/api/demand/")

    assert response.status_code == 200

    data = response.json()

    # Original 3 demands from the database

    assert len(data) == 4


def test_demand_post_admin(admin_client: TestClient):

    # test demand post
    response = admin_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "New Demand"})

    assert response.status_code == 200
    data = response.json()

    # # test if demand is created 
    response = admin_client.get("/api/demand/")

    data = response.json()
    demand_decs = [demand["Name"] for demand in data]
    assert ("New Demand" in demand_decs)



def test_demand_get_by_id(admin_client: TestClient):

    # post new dedmand to test get by id
    response = admin_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "Test Demand by ID"})
    data = response.json()
    new_id = data["CURR_DEMAND_ID"]

    # test demand get by id
    response = admin_client.get(f"/api/demand/{new_id}")

    assert response.status_code == 200

    data = response.json()
    assert data["ID"] == new_id
    assert data["Name"] == "Test Demand by ID"


def test_demand_delete_admin(admin_client: TestClient):

    # post new dedmand to test delete
    response = admin_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "Test Demand to Delete"})
    data = response.json()
    new_id = data["CURR_DEMAND_ID"]

    # test demand delete
    response = admin_client.delete(f"/api/demand/{new_id}")

    assert response.status_code == 200

    # test if demand is deleted
    response = admin_client.get("/api/demand/")

    data = response.json()
    demand_decs = [demand["Name"] for demand in data]
    assert ("Test Demand to Delete"not in demand_decs)


def test_delete_demand_in_use(admin_client: TestClient):

    # try to delete in use demand
    response = admin_client.delete("/api/demand/1")
    assert response.status_code == 412


def test_demand_put_admin(admin_client: TestClient):

    # post new dedmand to test put
    response = admin_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "Test Demand to Put"})
    data = response.json()
    new_id = data["CURR_DEMAND_ID"]

    # test demand put
    response = admin_client.put(f"/api/demand/{new_id}", json={"CURRENT_DEMAND_DESC": "Test Demand to Put Updated"})

    assert response.status_code == 200

    # test if demand is updated
    response = admin_client.get(f"/api/demand/{new_id}")

    data = response.json()
    assert data["ID"] == new_id
    assert data["Name"] == "Test Demand to Put Updated"


# Explorer Tests

# Demand should not be created by explorer
def test_demand_post_explorer(explorer_client: TestClient):

    # test demand post
    response = explorer_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "New Demand by Explorer"})

    assert response.status_code == 401

    # # test if demand is created 
    response = explorer_client.get("/api/demand/")

    data = response.json()
    demand_decs = [demand["Name"] for demand in data]
    assert ("New Demand by Explorer" not in demand_decs)


# Demand should not be updated by explorer
def test_demand_put_explorer(explorer_client: TestClient, admin_client: TestClient):

    # post new dedmand to test put
    response = admin_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "Test Demand to Put by Explorer"})
    data = response.json()
    new_id = data["CURR_DEMAND_ID"]

    # test demand put
    response = explorer_client.put(f"/api/demand/{new_id}", json={"CURRENT_DEMAND_DESC": "Test Demand to Put Updated by Explorer"})

    assert response.status_code == 401

    # test if demand is updated
    response = explorer_client.get(f"/api/demand/{new_id}")

    data = response.json()
    assert data["ID"] == new_id
    assert data["Name"] == "Test Demand to Put by Explorer"


def test_demand_delete_explorer(explorer_client: TestClient, admin_client: TestClient):

    # post new dedmand to test delete
    response = admin_client.post("/api/demand/", json={"CURRENT_DEMAND_DESC": "Test Demand to Delete by Explorer"})
    data = response.json()
    new_id = data["CURR_DEMAND_ID"]

    # test demand delete
    response = explorer_client.delete(f"/api/demand/{new_id}")

    assert response.status_code == 401

    # test if demand is deleted
    response = explorer_client.get("/api/demand/")

    data = response.json()
    demand_decs = [demand["Name"] for demand in data]
    assert ("Test Demand to Delete by Explorer" in demand_decs)