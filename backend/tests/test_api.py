from app import schemas, crud
import pytest

def test_read_root(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "MCMC Compliance Case Automation API is running"}

def test_create_and_read_case(client, db):
    case_in = schemas.CaseCreate(
        case_type="NC",
        subject="Test Case",
        description="Test Description",
        status="new",
        priority="high"
    )
    db_case = crud.create_case(db, case_in)
    
    response = client.get(f"/cases/{db_case.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["subject"] == "Test Case"
    assert data["case_type"] == "NC"

def test_read_cases(client, db):
    crud.create_case(db, schemas.CaseCreate(case_type="NC", subject="C1", status="new"))
    crud.create_case(db, schemas.CaseCreate(case_type="CD", subject="C2", status="new"))
    
    response = client.get("/cases")
    assert response.status_code == 200
    # The DB is fresh for each test due to transaction rollback in conftest
    assert len(response.json()) == 2

def test_update_case(client, db):
    db_case = crud.create_case(db, schemas.CaseCreate(case_type="NC", subject="Update Me", status="new"))
    
    response = client.patch(f"/cases/{db_case.id}", json={"status": "resolved"})
    assert response.status_code == 200
    assert response.json()["status"] == "resolved"
    # Check if resolved_at is set
    assert response.json()["resolved_at"] is not None

def test_get_stats(client, db):
    crud.create_case(db, schemas.CaseCreate(case_type="NC", subject="S1", status="new"))
    crud.create_case(db, schemas.CaseCreate(case_type="WBAS Audit", subject="S2", status="in-progress"))
    
    response = client.get("/stats")
    assert response.status_code == 200
    data = response.json()
    assert "cases_by_type" in data
    assert data["cases_by_type"]["NC"] == 1
    assert data["cases_by_type"]["WBAS Audit"] == 1
    assert data["cases_by_status"]["new"] == 1
    assert data["cases_by_status"]["in-progress"] == 1

def test_case_not_found(client):
    response = client.get("/cases/non-existent-id")
    assert response.status_code == 404
