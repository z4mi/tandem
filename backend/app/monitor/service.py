import httpx
from bs4 import BeautifulSoup
from sqlalchemy.orm import Session
from .. import models
import datetime
import uuid
import logging

logger = logging.getLogger(__name__)

class MonitorService:
    def __init__(self, db: Session):
        self.db = db

    async def poll_website(self, url: str):
        """
        Polls a website URL and extracts compliance postings.
        """
        logger.info(f"Polling website: {url}")
        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(url, timeout=30.0)
                response.raise_for_status()
                cases_data = self.parse_content(response.text, url)
                return self.process_new_cases(cases_data)
            except Exception as e:
                logger.error(f"Error polling {url}: {e}")
                return 0

    def parse_content(self, html: str, base_url: str):
        """
        Parses HTML content to find compliance items.
        Targeting common patterns found in MCMC or regulatory sites.
        """
        soup = BeautifulSoup(html, 'html.parser')
        extracted_items = []
        
        # Look for tables or list items that might contain compliance notices
        # For MCMC, we often see things in tables with links to PDFs or detail pages
        rows = soup.find_all('tr')
        if not rows:
            # Fallback to looking for divs that look like list items
            rows = soup.find_all('div', class_=['item', 'content', 'post'])

        for row in rows:
            links = row.find_all('a')
            for link in links:
                href = link.get('href')
                if not href or '#' in href or 'javascript' in href:
                    continue
                
                # Normalize URL
                if not href.startswith('http'):
                    from urllib.parse import urljoin
                    href = urljoin(base_url, href)
                
                # Basic heuristic: if it's a PDF or has 'compliance'/'enforcement' in URL
                if any(word in href.lower() for word in ['compliance', 'enforcement', 'register', 'audit', '.pdf']):
                    subject = link.get_text(strip=True) or "MCMC Compliance Posting"
                    description = row.get_text(strip=True)[:500] # Grab some context
                    
                    extracted_items.append({
                        "subject": subject,
                        "description": description,
                        "source_url": href,
                        "source_type": "website"
                    })
                    # Avoid duplicates in the same run
                    break 
                    
        return extracted_items

    def process_new_cases(self, cases_data: list):
        """
        Saves new cases to the database if they don't already exist.
        """
        created_count = 0
        for data in cases_data:
            # Check if case with this source_url already exists
            existing = self.db.query(models.Case).filter(models.Case.source_url == data['source_url']).first()
            if not existing:
                case_id = str(uuid.uuid4())
                # Generate a unique case number
                timestamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d')
                short_id = str(uuid.uuid4())[:8]
                case_number = f"WEB-{timestamp}-{short_id}"
                
                new_case = models.Case(
                    id=case_id,
                    case_number=case_number,
                    case_type="Unknown", # Will be analyzed later
                    status="new",
                    priority="medium",
                    subject=data['subject'],
                    description=data['description'],
                    source_url=data['source_url'],
                    source_type=data['source_type']
                )
                self.db.add(new_case)
                
                # Treat website posting as an 'email' from a system sender
                new_email = models.Email(
                    id=str(uuid.uuid4()),
                    case_id=case_id,
                    message_id=f"web-{uuid.uuid4()}@mcmc.gov.my",
                    sender="system-monitor@mcmc.gov.my",
                    subject=data['subject'],
                    body_text=data['description'],
                    received_at=datetime.datetime.now(datetime.timezone.utc)
                )
                self.db.add(new_email)
                
                # Trigger analysis
                from ..analysis.engine import perform_analysis
                perform_analysis(self.db, case_id)
                
                created_count += 1
                logger.info(f"Created new case from website: {case_number} - {data['source_url']}")
        
        if created_count > 0:
            self.db.commit()
            
        return created_count
