from app.core.settings import settings
from app.providers.base import ChatProvider
from app.providers.gemini import GeminiProvider
from app.providers.exceptions import InvalidModelException

class ProviderFactory:
    # 모델명칭(ID)과 처리할 실제 고유 Provider 키 매핑
    MODEL_PROVIDER_MAP = {
        "gemini-2.5-flash": "gemini",
        "gemini-1.5-pro": "gemini",
    }

    def __init__(self):
        # 고비용의 Provider 객체들을 싱글톤 형태로 관리하여 자원 낭비 제거
        self._providers = {
            "gemini": GeminiProvider(api_key=settings.GEMINI_API_KEY),
        }

    def get_provider(self, model_name: str) -> ChatProvider:
        provider_key = self.MODEL_PROVIDER_MAP.get(model_name)
        if not provider_key:
            raise InvalidModelException(model_name=model_name)

        provider = self._providers.get(provider_key)

        # 맵과 인스턴스 딕셔너리 불일치 시 발생할 원인 모를 None 에러 원천 차단
        if not provider:
            raise InvalidModelException(model_name=model_name)

        return provider

# 전역에서 재사용할 팩토리 인스턴스 생성
provider_factory = ProviderFactory()