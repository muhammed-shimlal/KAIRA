import time
import asyncio
from backend.app.providers.credentials.models import Credential, CredentialStatus

class CredentialEntity:
    """Thread-safe runtime wrapper for a single Credential."""

    def __init__(self, model: Credential):
        self.model = model
        self.lock = asyncio.Lock()

    async def acquire(self) -> str:
        async with self.lock:
            self.model.health.status = CredentialStatus.BUSY
            self.model.health.statistics.last_used = time.time()
            self.model.health.statistics.usage.requests += 1
            return self.model.api_key

    async def release_success(self, latency_ms: float, prompt_tokens: int = 0, completion_tokens: int = 0) -> None:
        async with self.lock:
            self.model.health.status = CredentialStatus.HEALTHY
            stats = self.model.health.statistics
            stats.last_success = time.time()
            stats.success_count += 1
            stats.usage.prompt_tokens += prompt_tokens
            stats.usage.completion_tokens += completion_tokens
            stats.usage.total_tokens += (prompt_tokens + completion_tokens)

            # Simple moving average for latency
            if stats.success_count == 1:
                stats.average_latency_ms = latency_ms
            else:
                stats.average_latency_ms = (stats.average_latency_ms * 0.9) + (latency_ms * 0.1)

            # Recover health
            stats.health_score = min(100.0, stats.health_score + 2.0)

    async def release_failure(self, status_code: int) -> None:
        async with self.lock:
            stats = self.model.health.statistics
            stats.last_failure = time.time()
            stats.failure_count += 1
            stats.health_score = max(0.0, stats.health_score - 10.0)

            if status_code == 429:
                self.model.health.status = CredentialStatus.RATE_LIMITED
                # Base cooldown: 60s * failures
                self.model.health.cooldown.cooldown_until = time.time() + (60.0 * stats.failure_count)
                self.model.health.cooldown.reason = "Rate Limit (429)"
            elif status_code in (401, 403):
                self.model.health.status = CredentialStatus.DISABLED
                self.model.health.cooldown.reason = f"Authentication Error ({status_code})"
                stats.health_score = 0.0
            elif status_code in (500, 502, 503):
                self.model.health.status = CredentialStatus.COOLDOWN
                self.model.health.cooldown.cooldown_until = time.time() + 30.0
                self.model.health.cooldown.reason = f"Server Error ({status_code})"
            else:
                self.model.health.status = CredentialStatus.FAILED
                self.model.health.cooldown.cooldown_until = time.time() + 10.0
                self.model.health.cooldown.reason = f"Unknown Error ({status_code})"

    def check_cooldown(self) -> None:
        """Check if cooldown is expired and recover."""
        if self.model.health.status in (CredentialStatus.RATE_LIMITED, CredentialStatus.COOLDOWN, CredentialStatus.FAILED):
            if time.time() >= self.model.health.cooldown.cooldown_until:
                self.model.health.status = CredentialStatus.HEALTHY
                self.model.health.cooldown.reason = ""
