from app.analysis import perform_analysis
from app.database import SessionLocal
from app import models, crud
import json

def test_analysis():
    db = SessionLocal()
    
    # Create a fresh case for analysis
    case = models.Case(
        case_number="ANALYSIS-TEST-001",
        case_type="Unknown",
        subject="URGENT: WBAS Audit request for Site C",
        description="Please provide the logs for Site C by 2026-12-31. This is required under CMA 1998 SECTION 105.",
        status="new"
    )
    db.add(case)
    db.commit()
    db.refresh(case)
    
    print(f"Before analysis: Type={case.case_type}, Priority={case.priority}, Deadline={case.deadline_at}")
    
    analyzed_case = perform_analysis(db, case.id)
    
    print(f"After analysis: Type={analyzed_case.case_type}, Priority={analyzed_case.priority}, Deadline={analyzed_case.deadline_at}")
    
    metadata = db.query(models.CaseMetadata).filter(models.CaseMetadata.case_id == case.id).first()
    if metadata:
        print(f"Metadata: {metadata.extracted_data}")
        
    db.close()

if __name__ == "__main__":
    test_analysis()
