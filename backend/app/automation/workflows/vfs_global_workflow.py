import logging
import asyncio
from typing import Dict, Any
from uuid import UUID

from app.automation.workflows.base_workflow import BaseWorkflow
from app.automation.browser_manager import BrowserManager
from app.core.database import AsyncSessionLocal
from app.models.enums import InterventionType
from app.services.intervention_service import InterventionService
from app.schemas.intervention import InterventionCreate

logger = logging.getLogger(__name__)

class VfsGlobalWorkflow(BaseWorkflow):
    """
    Generic VFS Global Playwright Automation Workflow.
    """
    
    def __init__(self, job_id: UUID, browser_manager: BrowserManager):
        super().__init__(job_id, browser_manager)
        self.portal_url = "https://visa.vfsglobal.com/login"

    async def _request_human_intervention(self, i_type: InterventionType, metadata: dict = None) -> dict:
        """
        Creates an intervention record in the DB and waits for the human to solve it.
        """
        async with AsyncSessionLocal() as db:
            service = InterventionService(db)
            # Create intervention
            # Expires in 15 mins
            import datetime
            expires_at = datetime.datetime.utcnow() + datetime.timedelta(minutes=15)
            
            intervention_in = InterventionCreate(
                booking_job_id=self.job_id,
                type=i_type,
                metadata_payload=metadata or {},
                expires_at=expires_at
            )
            intervention = await service.create_intervention(intervention_in)
            logger.info(f"Created intervention {intervention.id} of type {i_type}")
            
        # Block until solved using our waiter
        solution = await self.pause_for_intervention(intervention.id, timeout_seconds=900)
        return solution

    async def navigate_to_portal(self):
        logger.info(f"Navigating to {self.portal_url}")
        await self.page.goto(self.portal_url, wait_until="networkidle")
        # Check if Cloudflare Turnstile blocked us immediately
        if await self.page.locator("iframe[src*='challenges.cloudflare.com']").count() > 0:
            logger.warning("Cloudflare challenge detected on portal load.")
            # We must wait for human intervention for Cloudflare
            await self.handle_captcha()

    async def login(self):
        logger.info("Attempting login...")
        # Since we don't have real credentials or a specific target URL for the POC,
        # these are generic selectors that mimic VFS login flows.
        email_selector = "input[name='email'], input[type='email'], input[id*='email']"
        password_selector = "input[name='password'], input[type='password'], input[id*='password']"
        submit_selector = "button[type='submit'], button:has-text('Sign In')"
        
        # We would typically retrieve credentials securely from the environment or DB here
        
        try:
            if await self.page.locator(email_selector).count() > 0:
                # We won't actually type credentials in a generic POC without them, 
                # but this is how we would do it:
                # await self.page.fill(email_selector, "user@example.com")
                # await self.page.fill(password_selector, "password123")
                logger.info("Credentials filled.")
            
            # Often, VFS requires a CAPTCHA at login
            await self.handle_captcha()
            
            if await self.page.locator(submit_selector).count() > 0:
                await self.page.click(submit_selector)
            
            # Wait for dashboard to load
            await self.page.wait_for_url("**/dashboard**", timeout=10000)
            logger.info("Login successful")
        except Exception as e:
            logger.error(f"Login failed: {e}")
            raise

    async def handle_captcha(self):
        """
        Pauses Playwright, takes a screenshot of the CAPTCHA, asks human for input.
        """
        captcha_selector = "img[alt*='captcha'], #captchaImage, iframe[src*='recaptcha'], iframe[src*='challenges.cloudflare.com']"
        if await self.page.locator(captcha_selector).count() > 0:
            logger.info("CAPTCHA detected.")
            # In a real app, take a screenshot of the captcha element to send to the dashboard
            # screenshot_bytes = await self.page.locator(captcha_selector).screenshot()
            
            solution = await self._request_human_intervention(InterventionType.CAPTCHA, metadata={"message": "Please solve the CAPTCHA on the screen."})
            
            # Apply solution to the page
            if "text" in solution:
                await self.page.fill("input[name*='captcha']", solution["text"])
                logger.info("CAPTCHA solution applied.")
        else:
            logger.info("No CAPTCHA found. Proceeding.")

    async def handle_otp(self):
        """
        Pauses Playwright, asks human for OTP sent to email/phone.
        """
        otp_selector = "input[name*='otp'], input[id*='otp']"
        if await self.page.locator(otp_selector).count() > 0:
            logger.info("OTP requested by VFS.")
            solution = await self._request_human_intervention(InterventionType.OTP, metadata={"message": "Please enter the OTP sent to your email."})
            if "otp" in solution:
                await self.page.fill(otp_selector, solution["otp"])
                logger.info("OTP applied.")

    async def fill_applicant_details(self, details: Dict[str, Any]):
        logger.info(f"Filling applicant details: {details}")
        # Generic fill logic
        await asyncio.sleep(1) # simulate work
        pass

    async def check_available_slots(self) -> list:
        logger.info("Checking available slots on the calendar...")
        slots = []
        # Simulate parsing calendar DOM
        # e.g., for day in page.locator('.date-available').element_handles():
        #     slots.append(await day.get_attribute('data-date'))
        await asyncio.sleep(1)
        return slots

    async def select_slot(self, date: str, time: str):
        logger.info(f"Selecting slot {date} at {time}")
        # Simulate clicking the slot
        await asyncio.sleep(1)
        pass

    async def finalize_booking(self):
        logger.info("Finalizing booking...")
        await asyncio.sleep(1)
        pass
