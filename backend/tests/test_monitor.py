import pytest
import asyncio
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app import models
from app.monitor.service import MonitorService
import unittest.mock as mock

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_monitor.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    yield db
    db.close()
    Base.metadata.drop_all(bind=engine)

@pytest.mark.asyncio
async def test_poll_website_creates_cases(db):
    monitor = MonitorService(db)
    
    mock_html = """
    <html>
        <body>
            <table>
                <tr>
                    <td><a href="/en/compliance/notice-1.pdf">Compliance Notice 1</a></td>
                    <td>2026-06-07</td>
                </tr>
                <tr>
                    <td><a href="https://example.com/enforcement/action-2">Enforcement Action 2</a></td>
                    <td>2026-06-08</td>
                </tr>
            </table>
        </body>
    </html>
    """
    
    with mock.patch("httpx.AsyncClient.get") as mock_get:
        mock_response = mock.Mock()
        mock_response.status_code = 200
        mock_response.text = mock_html
        mock_response.raise_for_status = mock.Mock()
        mock_get.return_value = mock_response
        
        url = "https://www.mcmc.gov.my/en/compliance/registers"
        created_count = await monitor.poll_website(url)
        
        assert created_count == 2
        
        cases = db.query(models.Case).all()
        assert len(cases) == 2
        assert cases[0].source_type == "website"
        assert "notice-1.pdf" in cases[0].source_url
        assert "Action 2" in cases[1].subject

@pytest.mark.asyncio
async def test_poll_website_avoids_duplicates(db):
    monitor = MonitorService(db)
    
    # Pre-create a case
    existing_case = models.Case(
        id="existing-1",
        case_number="WEB-20260607-OLD",
        case_type="Unknown",
        status="new",
        source_url="https://www.mcmc.gov.my/en/compliance/notice-1.pdf",
        source_type="website"
    )
    db.add(existing_case)
    db.commit()
    
    mock_html = """
    <html>
        <body>
            <a href="/en/compliance/notice-1.pdf">Compliance Notice 1</a>
        </body>
    </html>
    """
    
    with mock.patch("httpx.AsyncClient.get") as mock_get:
        mock_response = mock.Mock()
        mock_response.status_code = 200
        mock_response.text = mock_html
        mock_response.raise_for_status = mock.Mock()
        mock_get.return_value = mock_response
        
        url = "https://www.mcmc.gov.my/en/compliance/registers"
        created_count = await monitor.poll_website(url)
        
        assert created_count == 0
        
        cases = db.query(models.Case).all()
        assert len(cases) == 1

if __name__ == "__main__":
    import sys
    import pytest
    sys.exit(pytest.main([__file__]))
