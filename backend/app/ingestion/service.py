import imaplib
import email
from email.header import decode_header
import os
from sqlalchemy.orm import Session
from app import crud, schemas, models
import datetime
import uuid

# Configuration (should be in .env)
IMAP_SERVER = os.getenv("IMAP_SERVER", "imap.gmail.com")
IMAP_USER = os.getenv("IMAP_USER", "user@example.com")
IMAP_PASSWORD = os.getenv("IMAP_PASSWORD", "password")
ATTACHMENT_DIR = os.getenv("ATTACHMENT_DIR", "./attachments")

if not os.path.exists(ATTACHMENT_DIR):
    os.makedirs(ATTACHMENT_DIR)

def classify_case_type(subject, body):
    subject_upper = subject.upper()
    if "WBAS AUDIT" in subject_upper:
        return "WBAS Audit"
    elif "NON-COMPLIANCE" in subject_upper or " NC " in subject_upper:
        return "NC"
    elif "COMMISSION DIRECTION" in subject_upper or " CD " in subject_upper:
        return "CD"
    return "Unknown"

def process_email(db: Session, raw_email):
    msg = email.message_from_bytes(raw_email)
    
    subject_raw = msg.get("Subject")
    if subject_raw:
        subject, encoding = decode_header(subject_raw)[0]
        if isinstance(subject, bytes):
            subject = subject.decode(encoding if encoding else "utf-8")
    else:
        subject = "(No Subject)"
    
    sender = msg.get("From") or "unknown@sender.com"
    message_id = msg.get("Message-ID") or f"gen-{uuid.uuid4()}"
    thread_id = msg.get("In-Reply-To") or message_id # Simple threading
    
    body = ""
    html_body = ""
    attachments = []

    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disposition = str(part.get("Content-Disposition"))
            
            payload = part.get_payload(decode=True)
            if not payload:
                continue

            if content_type == "text/plain" and "attachment" not in content_disposition:
                body += payload.decode(errors="replace")
            elif content_type == "text/html" and "attachment" not in content_disposition:
                html_body += payload.decode(errors="replace")
            elif "attachment" in content_disposition:
                filename = part.get_filename()
                if filename:
                    filepath = os.path.join(ATTACHMENT_DIR, f"{uuid.uuid4()}_{filename}")
                    with open(filepath, "wb") as f:
                        f.write(payload)
                    attachments.append({
                        "filename": filename,
                        "content_type": content_type,
                        "file_size": os.path.getsize(filepath),
                        "storage_path": filepath
                    })
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            content_type = msg.get_content_type()
            decoded_payload = payload.decode(errors="replace")
            if content_type == "text/html":
                html_body = decoded_payload
            else:
                body = decoded_payload

    # Threading logic
    existing_case = None
    if thread_id:
        existing_case = crud.get_case_by_thread_id(db, thread_id)
    
    if not existing_case:
        # Create new case
        case_type = classify_case_type(subject, body)
        case_create = schemas.CaseCreate(
            case_type=case_type,
            subject=subject,
            description=body[:500], # First 500 chars as description
            status="new",
            priority="medium"
        )
        existing_case = crud.create_case(db, case_create)
    
    # Store email
    email_schema = schemas.EmailBase(
        message_id=message_id,
        thread_id=thread_id,
        sender=sender,
        subject=subject,
        body_text=body,
        body_html=html_body,
        received_at=datetime.datetime.now(datetime.timezone.utc)
    )
    db_email = crud.create_email(db, email_schema, existing_case.id)
    
    # Store attachments
    for attach in attachments:
        attach_schema = schemas.AttachmentBase(**attach)
        crud.create_attachment(db, attach_schema, db_email.id, existing_case.id)
    
    # Trigger analysis after ingestion
    from ..analysis.engine import perform_analysis
    perform_analysis(db, existing_case.id)
    
    return existing_case

def poll_emails(db: Session):
    # Mocking IMAP poll
    # In real world, use imaplib to fetch UNSEEN emails
    pass
