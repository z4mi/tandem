from sqlalchemy.orm import Session
from sqlalchemy import func
from . import models, schemas
import datetime

def get_case(db: Session, case_id: str):
    return db.query(models.Case).filter(models.Case.id == case_id).first()

def get_cases(db: Session, skip: int = 0, limit: int = 100, case_type: str = None, status: str = None, priority: str = None):
    query = db.query(models.Case)
    if case_type:
        query = query.filter(models.Case.case_type == case_type)
    if status:
        query = query.filter(models.Case.status == status)
    if priority:
        query = query.filter(models.Case.priority == priority)
    return query.offset(skip).limit(limit).all()

def update_case(db: Session, case_id: str, case_update: schemas.CaseUpdate):
    db_case = get_case(db, case_id)
    if not db_case:
        return None
    update_data = case_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_case, key, value)
    if case_update.status == "resolved" and not db_case.resolved_at:
        db_case.resolved_at = datetime.datetime.now(datetime.timezone.utc)
    db.commit()
    db.refresh(db_case)
    return db_case

def get_case_emails(db: Session, case_id: str):
    return db.query(models.Email).filter(models.Email.case_id == case_id).all()

def get_case_attachments(db: Session, case_id: str):
    return db.query(models.Attachment).filter(models.Attachment.case_id == case_id).all()

def get_stats(db: Session):
    cases_by_type = dict(db.query(models.Case.case_type, func.count(models.Case.id)).group_by(models.Case.case_type).all())
    cases_by_status = dict(db.query(models.Case.status, func.count(models.Case.id)).group_by(models.Case.status).all())
    overdue_count = db.query(models.Case).filter(
        models.Case.deadline_at < datetime.datetime.now(datetime.timezone.utc),
        models.Case.status != "closed",
        models.Case.status != "resolved"
    ).count()
    return {
        "cases_by_type": cases_by_type,
        "cases_by_status": cases_by_status,
        "overdue_count": overdue_count
    }

def create_case(db: Session, case: schemas.CaseCreate):
    db_case = models.Case(**case.model_dump())
    db.add(db_case)
    db.commit()
    db.refresh(db_case)
    return db_case

def create_email(db: Session, email: schemas.EmailBase, case_id: str):
    db_email = models.Email(**email.model_dump(), case_id=case_id)
    db.add(db_email)
    db.commit()
    db.refresh(db_email)
    return db_email

def create_attachment(db: Session, attachment: schemas.AttachmentBase, email_id: str, case_id: str):
    db_attachment = models.Attachment(**attachment.model_dump(), email_id=email_id, case_id=case_id)
    db.add(db_attachment)
    db.commit()
    db.refresh(db_attachment)
    return db_attachment

def get_case_by_thread_id(db: Session, thread_id: str):
    email = db.query(models.Email).filter(models.Email.thread_id == thread_id).first()
    if email:
        return email.case
    return None

def create_notification(db: Session, case_id: str, recipient: str, channel: str, status: str = "pending"):
    db_notification = models.Notification(
        case_id=case_id,
        recipient=recipient,
        channel=channel,
        status=status
    )
    db.add(db_notification)
    db.commit()
    db.refresh(db_notification)
    return db_notification

def update_notification_status(db: Session, notification_id: str, status: str, error_message: str = None):
    db_notification = db.query(models.Notification).filter(models.Notification.id == notification_id).first()
    if db_notification:
        db_notification.status = status
        db_notification.sent_at = datetime.datetime.utcnow() if status == "sent" else None
        db_notification.error_message = error_message
        db.commit()
        db.refresh(db_notification)
    return db_notification
