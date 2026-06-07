from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from .database import Base
import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class Case(Base):
    __tablename__ = "cases"

    id = Column(String, primary_key=True, default=generate_uuid)
    case_number = Column(String, unique=True, index=True)
    case_type = Column(String, nullable=False, index=True)
    status = Column(String, nullable=False, default="new", index=True)
    priority = Column(String, default="medium")
    subject = Column(Text)
    description = Column(Text)
    received_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))
    deadline_at = Column(DateTime, index=True)
    resolved_at = Column(DateTime)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc), onupdate=lambda: datetime.datetime.now(datetime.timezone.utc))
    source_url = Column(String, unique=True, index=True)
    source_type = Column(String, default="email") # 'email' or 'website'

    emails = relationship("Email", back_populates="case")
    attachments = relationship("Attachment", back_populates="case")
    metadata_records = relationship("CaseMetadata", back_populates="case", uselist=False)
    notifications = relationship("Notification", back_populates="case")

class Email(Base):
    __tablename__ = "emails"

    id = Column(String, primary_key=True, default=generate_uuid)
    case_id = Column(String, ForeignKey("cases.id"), index=True)
    message_id = Column(String, unique=True, index=True)
    thread_id = Column(String)
    sender = Column(String, nullable=False, index=True)
    recipients = Column(Text)
    subject = Column(Text)
    body_text = Column(Text)
    body_html = Column(Text)
    received_at = Column(DateTime)
    raw_content_path = Column(Text)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))

    case = relationship("Case", back_populates="emails")
    attachments = relationship("Attachment", back_populates="email")

class Attachment(Base):
    __tablename__ = "attachments"

    id = Column(String, primary_key=True, default=generate_uuid)
    email_id = Column(String, ForeignKey("emails.id"))
    case_id = Column(String, ForeignKey("cases.id"), index=True)
    filename = Column(String, nullable=False)
    content_type = Column(String)
    file_size = Column(Integer)
    storage_path = Column(Text, nullable=False)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))

    email = relationship("Email", back_populates="attachments")
    case = relationship("Case", back_populates="attachments")

class CaseMetadata(Base):
    __tablename__ = "case_metadata"

    id = Column(String, primary_key=True, default=generate_uuid)
    case_id = Column(String, ForeignKey("cases.id"), unique=True)
    extracted_data = Column(Text)  # JSON string
    confidence_score = Column(Float)
    ai_model_version = Column(String)
    processed_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))

    case = relationship("Case", back_populates="metadata_records")

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(String, primary_key=True, default=generate_uuid)
    case_id = Column(String, ForeignKey("cases.id"), index=True)
    recipient = Column(String, nullable=False)
    channel = Column(String, nullable=False)
    status = Column(String, default="pending", index=True)
    sent_at = Column(DateTime)
    error_message = Column(Text)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))

    case = relationship("Case", back_populates="notifications")

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(String, primary_key=True, default=generate_uuid)
    entity_type = Column(String, index=True)
    entity_id = Column(String, index=True)
    action = Column(String)
    old_values = Column(Text)  # JSON string
    new_values = Column(Text)  # JSON string
    changed_by = Column(String)
    created_at = Column(DateTime, default=lambda: datetime.datetime.now(datetime.timezone.utc))
