from typing import List, Optional
from backend.app.providers.credentials.credential import CredentialEntity
from backend.app.providers.credentials.models import CredentialStatus
import random

class CredentialPool:
    """Manages all credentials for a specific provider."""

    def __init__(self, provider: str):
        self.provider = provider
        self.entities: List[CredentialEntity] = []

    def add(self, entity: CredentialEntity) -> None:
        self.entities.append(entity)

    def get_healthy(self) -> List[CredentialEntity]:
        # Perform auto-recovery check on request
        for entity in self.entities:
            entity.check_cooldown()
        return [e for e in self.entities if e.model.health.status == CredentialStatus.HEALTHY]

    def select_adaptive(self) -> Optional[CredentialEntity]:
        healthy = self.get_healthy()
        if not healthy:
            return None

        # Adaptive: Weight by health score, penalize token usage and latency
        def score(e: CredentialEntity) -> float:
            stats = e.model.health.statistics
            return stats.health_score - (stats.usage.total_tokens * 0.0001) - (stats.average_latency_ms * 0.01)

        healthy.sort(key=score, reverse=True)
        return healthy[0]
