import unittest
from unittest.mock import patch, MagicMock
from sqlalchemy.orm import Session
from app.notification.service import notify_case_teams
from app import models

class TestNotificationService(unittest.TestCase):

    @patch('app.notification.service.send_email')
    @patch('app.crud.create_notification')
    @patch('app.crud.update_notification_status')
    def test_notify_case_teams(self, mock_update, mock_create, mock_send):
        # Setup mock DB session
        db = MagicMock(spec=Session)
        
        # Setup mock case
        case_id = "test-case-id"
        mock_case = models.Case(
            id=case_id,
            case_type="WBAS Audit",
            priority="high",
            status="new",
            subject="Test Subject",
            description="Test Description",
            case_number="CASE-001"
        )
        mock_case.metadata_records = models.CaseMetadata(
            extracted_data='{"licensee": "Test Corp", "regulation_references": ["Reg A"], "summary": "Short summary"}'
        )
        
        db.query().filter().first.return_value = mock_case
        
        # Mock create_notification to return a mock notification with an id
        mock_notification = MagicMock()
        mock_notification.id = "notif-id"
        mock_create.return_value = mock_notification
        
        # Mock send_email to return success
        mock_send.return_value = (True, None)
        
        # Execute
        notify_case_teams(db, case_id)
        
        # Assertions
        # 1 rule for WBAS Audit + 1 rule for High priority
        # NOTIFICATION_RULES["WBAS Audit"] has 2 emails. 
        # PRIORITY_RULES["high"] has 1 email.
        # Total unique recipients: audit-team@example.com, compliance-officer@example.com, urgent-alerts@example.com
        
        self.assertEqual(mock_send.call_count, 3)
        self.assertEqual(mock_create.call_count, 3)
        self.assertEqual(mock_update.call_count, 3)
        
        # Check if high priority recipient was called
        calls = [call.args[0] for call in mock_send.call_args_list]
        self.assertIn("urgent-alerts@example.com", calls)
        self.assertIn("audit-team@example.com", calls)
        self.assertIn("compliance-officer@example.com", calls)

if __name__ == "__main__":
    unittest.main()
