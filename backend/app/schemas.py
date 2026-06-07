from pydantic import BaseModel, ConfigDict
from typing import List, Optional, Any
from datetime import datetime

class AttachmentBase(BaseModel):
    filename: str
    content_type: Optional[str] = None
    file_size: Optional[int] = None
    storage_path: str

class Attachment(AttachmentBase):
    id: str
    email_id: Optional[str] = None
    case_id: str
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class EmailBase(BaseModel):
    message_id: str
    thread_id: Optional[str] = None
    sender: str
    recipients: Optional[str] = None
    subject: Optional[str] = None
    body_text: Optional[str] = None
    body_html: Optional[str] = None
    received_at: Optional[datetime] = None

class Email(EmailBase):
    id: str
    case_id: Optional[str] = None
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class CaseMetadataBase(BaseModel):
    extracted_data: Optional[str] = None
    confidence_score: Optional[float] = None
    ai_model_version: Optional[str] = None

class CaseMetadata(CaseMetadataBase):
    id: str
    case_id: str
    processed_at: datetime
    model_config = ConfigDict(from_attributes=True)

class CaseBase(BaseModel):
    case_number: Optional[str] = None
    case_type: str
    status: str = "new"
    priority: str = "medium"
    subject: Optional[str] = None
    description: Optional[str] = None
    deadline_at: Optional[datetime] = None

class CaseCreate(CaseBase):
    pass

class CaseUpdate(BaseModel):
    status: Optional[str] = None
    priority: Optional[str] = None
    subject: Optional[str] = None
    description: Optional[str] = None
    deadline_at: Optional[datetime] = None

class Case(CaseBase):
    id: str
    received_at: datetime
    resolved_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    emails: List[Email] = []
    attachments: List[Attachment] = []
    metadata_records: Optional[CaseMetadata] = None

    model_config = ConfigDict(from_attributes=True)

class Stats(BaseModel):
    cases_by_type: dict
    cases_by_status: dict
    overdue_count: int
