import email
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from app.ingestion import process_email
from app.database import SessionLocal

def create_mock_email(subject, body, attachment_content=None):
    msg = MIMEMultipart()
    msg["Subject"] = subject
    msg["From"] = "test@mcmc.gov.my"
    msg["Message-ID"] = email.utils.make_msgid()
    
    msg.attach(MIMEText(body, "plain"))
    
    if attachment_content:
        part = MIMEApplication(attachment_content)
        part.add_header("Content-Disposition", "attachment", filename="evidence.txt")
        msg.attach(part)
        
    return msg.as_bytes()

def test_ingestion():
    db = SessionLocal()
    
    # 1. Test WBAS Audit ingestion
    raw_email1 = create_mock_email(
        "Notice: WBAS Audit 2026", 
        "This is an audit notice for your site.",
        b"Evidence data"
    )
    case1 = process_email(db, raw_email1)
    print(f"Created Case: {case1.id}, Type: {case1.case_type}")
    
    # 2. Test NC ingestion
    raw_email2 = create_mock_email(
        "Non-Compliance notification - Site B", 
        "Site B is not compliant."
    )
    case2 = process_email(db, raw_email2)
    print(f"Created Case: {case2.id}, Type: {case2.case_type}")
    
    # 3. Test Threading
    msg_id2 = email.message_from_bytes(raw_email2)["Message-ID"]
    raw_email3 = MIMEMultipart()
    raw_email3["Subject"] = "Re: Non-Compliance notification - Site B"
    raw_email3["From"] = "licensee@example.com"
    raw_email3["Message-ID"] = email.utils.make_msgid()
    raw_email3["In-Reply-To"] = msg_id2
    raw_email3.attach(MIMEText("I will fix it.", "plain"))
    
    case3 = process_email(db, raw_email3.as_bytes())
    print(f"Associated with Case: {case3.id}, Emails count: {len(case3.emails)}")

    db.close()

if __name__ == "__main__":
    test_ingestion()
