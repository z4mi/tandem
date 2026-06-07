from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from . import crud, models, schemas
from .database import engine, get_db

from contextlib import asynccontextmanager
from .monitor.scheduler import monitor_task
import asyncio

# Create the database tables
models.Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Start background monitor task
    monitor_job = asyncio.create_task(monitor_task())
    yield
    # Clean up
    monitor_job.cancel()
    try:
        await monitor_job
    except asyncio.CancelledError:
        pass

app = FastAPI(title="MCMC Compliance Case Automation API", lifespan=lifespan)

@app.get("/cases", response_model=List[schemas.Case])
def read_cases(
    skip: int = 0, 
    limit: int = 100, 
    case_type: Optional[str] = None, 
    status: Optional[str] = None, 
    priority: Optional[str] = None,
    db: Session = Depends(get_db)
):
    cases = crud.get_cases(db, skip=skip, limit=limit, case_type=case_type, status=status, priority=priority)
    return cases

@app.get("/cases/{case_id}", response_model=schemas.Case)
def read_case(case_id: str, db: Session = Depends(get_db)):
    db_case = crud.get_case(db, case_id=case_id)
    if db_case is None:
        raise HTTPException(status_code=404, detail="Case not found")
    return db_case

@app.patch("/cases/{case_id}", response_model=schemas.Case)
def update_case(case_id: str, case_update: schemas.CaseUpdate, db: Session = Depends(get_db)):
    db_case = crud.update_case(db, case_id=case_id, case_update=case_update)
    if db_case is None:
        raise HTTPException(status_code=404, detail="Case not found")
    return db_case

@app.get("/cases/{case_id}/emails", response_model=List[schemas.Email])
def read_case_emails(case_id: str, db: Session = Depends(get_db)):
    return crud.get_case_emails(db, case_id=case_id)

@app.get("/cases/{case_id}/attachments", response_model=List[schemas.Attachment])
def read_case_attachments(case_id: str, db: Session = Depends(get_db)):
    return crud.get_case_attachments(db, case_id=case_id)

@app.get("/stats", response_model=schemas.Stats)
def read_stats(db: Session = Depends(get_db)):
    return crud.get_stats(db)

@app.get("/")
def read_root():
    return {"message": "MCMC Compliance Case Automation API is running"}
