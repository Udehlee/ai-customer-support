from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Customer Support"
    debug: bool = False
    environment: str = "development"

    # LLM Configuration
    llm_provider: str 
    anthropic_api_key: str
    groq_api_key: str

    # Fallback Configuration
    fallback_enabled: bool = True
    fallback_provider: str 

    # Model Configuration
    anthropic_model: str
    groq_model: str

    # Embedding Configuration
    embedding_model: str
    gemini_api_key: str

    # Database Configuration
    database_url: str

    # Slack Configuration
    slack_bot_token: str
    slack_channel_id: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()