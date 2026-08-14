from abc import ABC, abstractmethod
from typing import Dict, Any
from playwright.async_api import Page
from uuid import UUID
import logging

from app.automation.browser_manager import BrowserManager
from app.automation.session_manager import SessionManager
from app.automation.intervention_waiter import InterventionWaiter

logger = logging.getLogger(__name__)

class BaseWorkflow(ABC):
    """
    Abstract base class for all VFS route workflows.
    Specific country pairs will subclass this to provide custom DOM selectors.
    """
    def __init__(self, job_id: UUID, browser_manager: BrowserManager):
        self.job_id = job_id
        self.browser_manager = browser_manager
        self.page: Page = None
        self.context = None

    async def initialize(self):
        self.context = await self.browser_manager.new_context()
        self.page = await self.context.new_page()
        logger.info(f"Initialized workflow for job {self.job_id}")

    async def check_rate_limits(self):
        """
        Scans the page content for common VFS rate limit messages.
        Raises RateLimitExceededException if detected.
        """
        if not self.page:
            return
            
        content = await self.page.content()
        content_lower = content.lower()
        
        rate_limit_phrases = [
            "too many requests",
            "you have been blocked",
            "rate limit exceeded",
            "429"
        ]
        
        for phrase in rate_limit_phrases:
            if phrase in content_lower:
                from app.automation.exceptions import RateLimitExceededException
                logger.error(f"Rate limit detected: {phrase}")
                raise RateLimitExceededException(f"VFS Rate Limit Detected: {phrase}")

    async def pause_for_intervention(self, intervention_id: UUID, timeout_seconds: int = 300) -> dict:
        """
        Pauses the workflow and delegates to InterventionWaiter to block until a human solves it.
        """
        logger.warning(f"Workflow paused. Waiting for human intervention {intervention_id}")
        return await InterventionWaiter.wait_for_solution(intervention_id, timeout_seconds)

    @abstractmethod
    async def navigate_to_portal(self):
        pass

    @abstractmethod
    async def login(self):
        pass

    @abstractmethod
    async def handle_captcha(self):
        pass

    @abstractmethod
    async def handle_otp(self):
        pass

    @abstractmethod
    async def fill_applicant_details(self, details: Dict[str, Any]):
        pass

    @abstractmethod
    async def check_available_slots(self) -> list:
        pass

    @abstractmethod
    async def select_slot(self, date: str, time: str):
        pass

    @abstractmethod
    async def finalize_booking(self):
        pass
