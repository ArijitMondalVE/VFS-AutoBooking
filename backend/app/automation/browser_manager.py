import logging
import random
from playwright.async_api import async_playwright, Browser, BrowserContext

logger = logging.getLogger(__name__)

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
]

class BrowserManager:
    """
    Context manager for Playwright browser lifecycle.
    """
    def __init__(self, headless: bool = True, proxy: dict = None):
        self.headless = headless
        self.proxy = proxy
        self.playwright = None
        self.browser: Browser = None

    async def __aenter__(self):
        self.playwright = await async_playwright().start()
        
        launch_options = {
            "headless": self.headless,
            "args": [
                "--disable-blink-features=AutomationControlled",
                "--disable-infobars",
                "--no-sandbox",
                "--disable-setuid-sandbox"
            ]
        }
        
        if self.proxy:
            launch_options["proxy"] = self.proxy
            
        logger.info(f"Launching chromium with headless={self.headless}")
        self.browser = await self.playwright.chromium.launch(**launch_options)

    async def stop(self):
        if self.browser:
            await self.browser.close()
            logger.info("Browser closed.")
        if self.playwright:
            await self.playwright.stop()
            logger.info("Playwright stopped.")

    async def new_context(self, **kwargs) -> BrowserContext:
        """
        Create a new incognito context. Used to isolate different booking jobs.
        """
        if not self.browser:
            raise RuntimeError("Browser is not initialized. Call start() first.")
            
        # Default options to evade detection
        context_options = {
            "viewport": {"width": 1920, "height": 1080},
            "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "locale": "en-US",
            "timezone_id": "Europe/London",
        }
        
        context_options.update(kwargs)
        
        context = await self.browser.new_context(**context_options)
        
        # Hide webdriver flag
        await context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
        
        return context
