import os
import pytest
from unittest.mock import MagicMock, patch
from app.ingestion.service import process_email

def test_process_normal_email(db, fixtures_dir):
    with open(os.path.join(fixtures_dir, "normal.eml"), "rb") as f:
        raw_email = f.read()
    
    with patch("app.ingestion.service.crud") as mock_crud:
        # Setup mocks
        mock_crud.get_case_by_thread_id.return_value = None
        mock_case = MagicMock()
        mock_case.id = "test-case-id"
        mock_crud.create_case.return_value = mock_case
        
        mock_email = MagicMock()
        mock_email.id = "test-email-id"
        mock_crud.create_email.return_value = mock_email
        
        # Execute
        result_case = process_email(db, raw_email)
        
        # Verify
        assert result_case.id == "test-case-id"
        mock_crud.create_case.assert_called_once()
        _, case_create = mock_crud.create_case.call_args[0]
        assert case_create.case_type == "WBAS Audit"
        assert "WBAS Audit - Case 123" in case_create.subject
        
        mock_crud.create_email.assert_called_once()
        assert mock_crud.create_attachment.call_count == 1

def test_process_unicode_email(db, fixtures_dir):
    with open(os.path.join(fixtures_dir, "unicode.eml"), "rb") as f:
        raw_email = f.read()
    
    with patch("app.ingestion.service.crud") as mock_crud:
        mock_crud.get_case_by_thread_id.return_value = None
        mock_case = MagicMock()
        mock_case.id = "unicode-case-id"
        mock_crud.create_case.return_value = mock_case
        mock_crud.create_email.return_value = MagicMock(id="email-id")
        
        process_email(db, raw_email)
        
        _, case_create = mock_crud.create_case.call_args[0]
        assert "Non-Compliance" in case_create.subject
        assert "法規遵反" in case_create.subject

def test_process_html_only_email(db, fixtures_dir):
    with open(os.path.join(fixtures_dir, "html_only.eml"), "rb") as f:
        raw_email = f.read()
    
    with patch("app.ingestion.service.crud") as mock_crud:
        mock_crud.get_case_by_thread_id.return_value = None
        mock_case = MagicMock()
        mock_case.id = "html-case-id"
        mock_crud.create_case.return_value = mock_case
        mock_crud.create_email.return_value = MagicMock(id="email-id")
        
        process_email(db, raw_email)
        
        _, email_data, case_id = mock_crud.create_email.call_args[0]
        assert "<html>" in email_data.body_html
        assert "Notice" in email_data.body_html

def test_process_malformed_email(db, fixtures_dir):
    with open(os.path.join(fixtures_dir, "malformed.eml"), "rb") as f:
        raw_email = f.read()
    
    with patch("app.ingestion.service.crud") as mock_crud:
        mock_crud.get_case_by_thread_id.return_value = None
        mock_case = MagicMock()
        mock_case.id = "malformed-case-id"
        mock_crud.create_case.return_value = mock_case
        mock_email = MagicMock()
        mock_email.id = "email-id"
        mock_crud.create_email.return_value = mock_email
        
        # Expecting it might fail or handle gracefully
        # If it fails, we should document it.
        try:
            process_email(db, raw_email)
        except Exception as e:
            pytest.fail(f"process_email failed with malformed email: {e}")

def test_process_encrypted_pdf_email(db, fixtures_dir):
    with open(os.path.join(fixtures_dir, "encrypted_pdf.eml"), "rb") as f:
        raw_email = f.read()
    
    with patch("app.ingestion.service.crud") as mock_crud:
        mock_crud.get_case_by_thread_id.return_value = None
        mock_case = MagicMock()
        mock_case.id = "encrypted-case-id"
        mock_crud.create_case.return_value = mock_case
        mock_crud.create_email.return_value = MagicMock(id="email-id")
        
        process_email(db, raw_email)
        
        # Verify attachment was recorded
        assert mock_crud.create_attachment.call_count == 1
        _, attach_data, email_id, case_id = mock_crud.create_attachment.call_args[0]
        assert attach_data.filename == "encrypted_direction.pdf"
        assert attach_data.content_type == "application/pdf"
