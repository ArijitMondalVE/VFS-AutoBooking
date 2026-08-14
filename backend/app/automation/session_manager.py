import json
import logging
from playwright.async_api import BrowserContext
from typing import Optional

logger = logging.getLogger(__name__)

class SessionManager:
    """
    Manages Playwright sessions (cookies and local storage).
    In a real implementation, this might persist to Redis or PostgreSQL to resume sessions later.
    """
    
    @staticmethod
    async def save_session(context: BrowserContext) -> str:
        """
        Extracts cookies and local storage state into a JSON string.
        """
        try:
            state = await context.storage_state()
            return json.dumps(state)
        except Exception as e:
            logger.error(f"Failed to save session state: {e}")
            return "{}"

    @staticmethod
    async def load_session(context: BrowserContext, state_json: str):
        """
        Applies a previously saved state to a new context.
        Note: Playwright usually accepts storage_state at context creation, 
        but we can manually set cookies here if modifying an existing context.
        """
        try:
            if not state_json or state_json == "{}":
                return
                
            state = json.loads(state_json)
            cookies = state.get("cookies", [])
            if cookies:
                await context.add_cookies(cookies)
                
            # Note: setting localStorage mid-session requires executing JS in a page.
            # Usually it's better to pass `storage_state=state` into `browser.new_context()`
            logger.info("Session state (cookies) loaded into context.")
        except Exception as e:
            logger.error(f"Failed to load session state: {e}")
