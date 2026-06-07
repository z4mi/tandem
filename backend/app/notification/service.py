import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import os
import json
import logging
from sqlalchemy.orm import Session
from .. import crud, models
from .config import NOTIFICATION_RULES, PRIORITY_RULES

# SMTP Configuration
SMTP_HOST = os.getenv("SMTP_HOST", "localhost")
SMTP_PORT = int(os.getenv("SMTP_PORT", "1025")) # Default to Mailhog or similar
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
SMTP_FROM = os.getenv("SMTP_FROM", "compliance-system@example.com")

logger = logging.getLogger(__name__)

def send_email(to_email, subject, body):
    """Sends a simple email via SMTP."""
    msg = MIMEMultipart()
    msg["From"] = SMTP_FROM
    msg["To"] = to_email
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as server:
            if SMTP_USER and SMTP_PASSWORD:
                server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
        return True, None
    except Exception as e:
        logger.error(f"Failed to send email to {to_email}: {e}")
        return False, str(e)

def notify_case_teams(db: Session, case_id: str):
    """
    Identifies teams to notify for a given case and sends them alerts.
    """
    case = db.query(models.Case).filter(models.Case.id == case_id).first()
    if not case:
        logger.error(f"Case {case_id} not found for notification.")
        return

    # Get metadata for key data
    metadata = case.metadata_records
    extracted_data = {}
    if metadata and metadata.extracted_data:
        try:
            extracted_data = json.loads(metadata.extracted_data)
        except json.JSONDecodeError:
            pass

    # Determine recipients based on case type
    recipients = set(NOTIFICATION_RULES.get(case.case_type, NOTIFICATION_RULES["Unknown"]))
    
    # Add priority-based recipients
    priority_recipients = PRIORITY_RULES.get(case.priority.lower(), [])
    recipients.update(priority_recipients)

    # Prepare notification content
    subject = f"[{case.priority.upper()}] MCMC Compliance Alert: {case.case_type} - {case.case_number or 'New'}"
    
    body = f"""
MCMC Compliance Alert

Case Type: {case.case_type}
Priority: {case.priority}
Status: {case.status}
Deadline: {case.deadline_at or 'Not specified'}

Summary:
{case.subject}

Description:
{case.description[:500]}...

Key Extracted Data:
- Licensee: {extracted_data.get('licensee', 'Unknown')}
- Regulations: {", ".join(extracted_data.get('regulation_references', []))}
- Summary: {extracted_data.get('summary', 'N/A')}

View Case Details: http://localhost:3000/cases/{case.id}
"""

    for recipient in recipients:
        # Create pending notification record
        db_notification = crud.create_notification(
            db, 
            case_id=case.id, 
            recipient=recipient, 
            channel="email", 
            status="pending"
        )
        
        # Attempt to send
        success, error_message = send_email(recipient, subject, body)
        
        # Update status
        status = "sent" if success else "failed"
        crud.update_notification_status(db, db_notification.id, status, error_message)
        
        if success:
            logger.info(f"Notification sent to {recipient} for case {case.id}")
        else:
            logger.error(f"Notification failed for {recipient} for case {case.id}: {error_message}")
