from backend.app.config.loader import load_json_config
from backend.app.config.validators import (
    AppConfig, ProviderConfig, VoiceConfig, UIConfig, SkillsConfig,
    LoggingConfig, SafetyConfig, ModelsConfig, LanguagesConfig,
    DashboardConfig, InternetConfig
)

class ConfigManager:
    def __init__(self):
        self._app = AppConfig(**load_json_config("app.json"))
        self._providers = ProviderConfig(**load_json_config("providers.json"))
        self._voice = VoiceConfig(**load_json_config("voice.json"))
        self._ui = UIConfig(**load_json_config("ui.json"))
        self._skills = SkillsConfig(**load_json_config("skills.json"))
        self._logging = LoggingConfig(**load_json_config("logging.json"))
        self._safety = SafetyConfig(**load_json_config("safety.json"))
        self._models = ModelsConfig(**load_json_config("models.json"))
        self._languages = LanguagesConfig(**load_json_config("languages.json"))
        self._dashboard = DashboardConfig(**load_json_config("dashboard.json"))
        self._internet = InternetConfig(**load_json_config("internet.json"))

    def get_app(self) -> AppConfig:
        return self._app

    def get_providers(self) -> ProviderConfig:
        return self._providers

    def get_voice(self) -> VoiceConfig:
        return self._voice

    def get_ui(self) -> UIConfig:
        return self._ui

    def get_skills(self) -> SkillsConfig:
        return self._skills

    def get_logging(self) -> LoggingConfig:
        return self._logging

    def get_safety(self) -> SafetyConfig:
        return self._safety

    def get_models(self) -> ModelsConfig:
        return self._models

    def get_languages(self) -> LanguagesConfig:
        return self._languages

    def get_dashboard(self) -> DashboardConfig:
        return self._dashboard

    def get_internet(self) -> InternetConfig:
        return self._internet
