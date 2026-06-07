from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app import models
import datetime
import uuid

def seed():
    db = SessionLocal()
    
    # Create the tables
    models.Base.metadata.create_all(bind=engine)
    
    # Check if we already have cases
    if db.query(models.Case).count() > 0:
        print("Database already seeded")
        return

    # Create dummy cases
    case1_id = str(uuid.uuid4())
    case1 = models.Case(
        id=case1_id,
        case_number="CASE-2026-001",
        case_type="NC",
        status="new",
        priority="high",
        subject="Non-compliance notification for Site A",
        description="Site A has failed to comply with regulation X.",
        deadline_at=datetime.datetime.utcnow() + datetime.timedelta(days=7)
    )
    
    case2_id = str(uuid.uuid4())
    case2 = models.Case(
        id=case2_id,
        case_number="CASE-2026-002",
        case_type="WBAS Audit",
        status="in-progress",
        priority="medium",
        subject="WBAS Audit for Q1",
        description="Quarterly WBAS audit scheduled for all sites.",
        deadline_at=datetime.datetime.utcnow() + datetime.timedelta(days=14)
    )
    
    db.add(case1)
    db.add(case2)
    db.commit()

    # Create dummy emails
    email1 = models.Email(
        id=str(uuid.uuid4()),
        case_id=case1_id,
        message_id="<msg-1@mcmc.gov.my>",
        sender="compliance@mcmc.gov.my",
        subject="Notice of Non-compliance",
        body_text="Dear Licensee, Site A is in non-compliance...",
        received_at=datetime.datetime.utcnow()
    )
    
    db.add(email1)
    db.commit()

    # Create dummy attachments
    attach1 = models.Attachment(
        id=str(uuid.uuid4()),
        case_id=case1_id,
        email_id=email1.id,
        filename="NC_Notice.pdf",
        content_type="application/pdf",
        file_size=1024,
        storage_path="/storage/NC_Notice.pdf"
    )
    
    db.add(attach1)
    db.commit()

    print("Database seeded successfully")
    db.close()

if __name__ == "__main__":
    seed()
