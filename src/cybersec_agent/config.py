from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    llm_base_url: str = "http://localhost:11434/v1"
    llm_api_key: str = "local"
    llm_model: str = "qwen2.5:7b"
    llm_temperature: float = 0.0
    agent_max_steps: int = 8
    api_host: str = "0.0.0.0"
    api_port: int = 8000


settings = Settings()
