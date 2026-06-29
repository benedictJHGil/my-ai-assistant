from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # 시스템 환경 변수에서 GEMINI_API_KEY를 자동으로 매핑
    GEMINI_API_KEY: str

    model_config = SettingsConfigDict(
        extra="ignore"
    )

# 전역 싱글톤 인스턴스
settings = Settings()