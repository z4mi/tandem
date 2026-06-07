import asyncio
import logging
from ..database import SessionLocal
from .service import MonitorService
import os

logger = logging.getLogger(__name__)

# List of URLs to monitor, could be moved to a config file or DB
MCMC_URLS = os.getenv("MONITOR_URLS", "https://www.mcmc.gov.my/en/compliance/registers,https://www.mcmc.gov.my/en/compliance/enforcement/register-of-individual-licenses").split(",")
POLL_INTERVAL = int(os.getenv("MONITOR_POLL_INTERVAL", "3600")) # 1 hour

async def monitor_task():
    """
    Main background task for monitoring websites.
    """
    logger.info("Starting Website Monitor scheduler...")
    while True:
        db = SessionLocal()
        try:
            service = MonitorService(db)
            for url in MCMC_URLS:
                if not url.strip():
                    continue
                created_count = await service.poll_website(url.strip())
                if created_count > 0:
                    logger.info(f"Monitor: Created {created_count} new cases from {url}")
        except Exception as e:
            logger.error(f"Error in monitor task loop: {e}", exc_info=True)
        finally:
            db.close()
            
        logger.info(f"Monitor: Sleeping for {POLL_INTERVAL} seconds...")
        await asyncio.sleep(POLL_INTERVAL)

def start_scheduler():
    """
    Starts the monitor task in a background thread or event loop.
    This can be called from FastAPI lifespan.
    """
    loop = asyncio.get_event_loop()
    if loop.is_running():
        asyncio.create_task(monitor_task())
    else:
        loop.run_until_complete(monitor_task())
