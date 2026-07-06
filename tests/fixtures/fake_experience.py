from backend.app.experience.engine.engine import ExperienceEngine
from backend.app.experience.models.models import ResponsePackage

class FakeExperienceEngine(ExperienceEngine):
    async def generate_experience(self, intent, execution_result, skill_result, request_context, provider_metadata, safety_decision, language_decision) -> ResponsePackage:
        return ResponsePackage(
            request_id="fake_req",
            session_id="fake_ses",
            device_id="fake_dev",
            timestamp=0.0,
            language="en",
            safety_status="Allowed",
            speech_text="Mock response generated."
        )
