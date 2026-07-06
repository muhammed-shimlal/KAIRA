class ProviderEvents:
    """Provider-specific event constants used across the EventBus."""
    INITIALIZED = "provider.initialized"
    UNAVAILABLE = "provider.unavailable"
    RECOVERED = "provider.recovered"
    SELECTED = "provider.selected"
    HEALTH_CHANGED = "provider.health_changed"
