from uuid import UUID
import logging
from app.models.enums import AutomationState, BookingStatus

logger = logging.getLogger(__name__)

class StateMachine:
    def __init__(self, job_id: UUID, workflow=None):
        self.job_id = job_id
        self.current_state = AutomationState.CREATED
        self.status = BookingStatus.DRAFT
        self.workflow = workflow # Injected BaseWorkflow instance

    async def transition_to(self, new_state: AutomationState):
        logger.info(f"Job {self.job_id} transitioning from {self.current_state} to {new_state}")
        # Transition logic goes here (e.g. updating DB, recording audit log, checking valid transitions)
        self.current_state = new_state
        
        # Depending on state, update status
        if new_state == AutomationState.COMPLETED:
            self.status = BookingStatus.BOOKING_SUCCESSFUL
        elif new_state == AutomationState.FAILED:
            self.status = BookingStatus.FAILED
        elif new_state in [AutomationState.CAPTCHA_REQUIRED, AutomationState.OTP_REQUIRED, AutomationState.MFA_REQUIRED]:
            self.status = BookingStatus.MANUAL_ACTION_REQUIRED

    async def execute_current_state(self):
        logger.info(f"Executing state {self.current_state} for job {self.job_id}")
        
        if not self.workflow:
            logger.warning("No workflow injected into StateMachine. Running in dry mode.")
            return

        try:
            if self.current_state == AutomationState.INITIALIZING:
                await self.workflow.initialize()
                await self.transition_to(AutomationState.NAVIGATING)
            elif self.current_state == AutomationState.NAVIGATING:
                await self.workflow.navigate_to_portal()
                await self.transition_to(AutomationState.LOGIN_REQUIRED)
            elif self.current_state == AutomationState.LOGIN_REQUIRED:
                await self.workflow.login()
                await self.transition_to(AutomationState.MONITORING)
            # Future phases will fill out the rest of the switch statement
        except Exception as e:
            logger.error(f"Workflow execution failed at {self.current_state}: {e}")
            await self.transition_to(AutomationState.FAILED)
