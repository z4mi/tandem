import re
import json
from pypdf import PdfReader
from sqlalchemy.orm import Session
from app import crud, models, schemas
import datetime

# LLM Prompt Template for Case Extraction
LLM_PROMPT_TEMPLATE = """
You are an expert compliance analyst for MCMC (Malaysian Communications and Multimedia Commission).
Analyze the following email and its attachments to extract structured compliance data.

EMAIL SUBJECT: {subject}
EMAIL BODY: {body}
ATTACHMENTS TEXT: {attachments_text}

Extract the following fields in JSON format:
1. case_type: One of "WBAS Audit", "NC", "CD"
2. priority: One of "low", "medium", "high", "critical"
3. deadline: ISO format date if mentioned
4. licensee: Name of the party or licensee involved
5. regulation_references: List of specific regulations mentioned (e.g., "CMA 1998 Section 105")
6. summary: A brief 2-sentence summary of the compliance matter

JSON OUTPUT:
"""

def extract_text_from_pdf(filepath):
    try:
        reader = PdfReader(filepath)
        text = ""
        for page in reader.pages:
            text += page.extract_text()
        return text
    except Exception as e:
        print(f"Error extracting PDF text: {e}")
        return ""

def analyze_case_regex(subject, body, attachments_text):
    # Fallback regex-based extraction
    subject_upper = subject.upper()
    body_upper = body.upper()
    
    # Type classification
    case_type = "NC"
    if "WBAS" in subject_upper or "AUDIT" in subject_upper:
        case_type = "WBAS Audit"
    elif "DIRECTION" in subject_upper or " CD " in subject_upper:
        case_type = "CD"
        
    # Priority
    priority = "medium"
    if "URGENT" in subject_upper or "CRITICAL" in subject_upper or "IMMEDIATE" in body_upper:
        priority = "high"
        
    # Deadline extraction (simple)
    deadline = None
    date_match = re.search(r"(\d{4}-\d{2}-\d{2})", body)
    if date_match:
        deadline = date_match.group(1)
        
    # Regulation references
    regs = re.findall(r"(CMA\s+\d{4}|SECTION\s+\d+)", body_upper)
    
    return {
        "case_type": case_type,
        "priority": priority,
        "deadline": deadline,
        "regulation_references": list(set(regs)),
        "licensee": "Unknown",
        "summary": body[:200]
    }

def perform_analysis(db: Session, case_id: str):
    case = crud.get_case(db, case_id)
    if not case:
        return None
        
    attachments_text = ""
    for attachment in case.attachments:
        if attachment.content_type == "application/pdf":
            attachments_text += f"\nFILE: {attachment.filename}\n"
            attachments_text += extract_text_from_pdf(attachment.storage_path)
            
    # In a real app, we would call an LLM API here.
    # For now, use the regex fallback.
    extracted_data = analyze_case_regex(case.subject, case.description, attachments_text)
    
    # Store in case_metadata
    metadata = models.CaseMetadata(
        case_id=case.id,
        extracted_data=json.dumps(extracted_data),
        confidence_score=0.8, # Mock confidence
        ai_model_version="regex-fallback-1.0",
        processed_at=datetime.datetime.utcnow()
    )
    
    # Update case with extracted info
    case.case_type = extracted_data["case_type"]
    case.priority = extracted_data["priority"]
    if extracted_data["deadline"]:
        try:
            case.deadline_at = datetime.datetime.fromisoformat(extracted_data["deadline"])
        except:
            pass
            
    db.add(metadata)
    db.commit()
    db.refresh(case)
    
    # Trigger Notifications
    from ..notification.service import notify_case_teams
    notify_case_teams(db, case.id)
    
    return case
