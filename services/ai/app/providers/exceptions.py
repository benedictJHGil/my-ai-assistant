class BaseProviderException(Exception):
    """모든 Provider 예외의 최상위 추상 클래스"""
    def __init__(self, code: str, message: str, details: str = None):
        self.code = code
        self.message = message
        self.details = details
        super().__init__(self.message)

class InvalidModelException(BaseProviderException):
    def __init__(self, model_name: str):
        super().__init__(
            code="INVALID_MODEL_NAME",
            message=f"지원하지 않는 모델명입니다: {model_name}"
        )

class ProviderTimeoutException(BaseProviderException):
    def __init__(self, details: str = None):
        super().__init__("PROVIDER_TIMEOUT", "AI 모델 응답 시간이 초과되었습니다.", details)

class ProviderRateLimitException(BaseProviderException):
    def __init__(self, details: str = None):
        super().__init__("PROVIDER_RATE_LIMIT", "API 호출 할당량을 초과했습니다.", details)

class ProviderFetchException(BaseProviderException):
    def __init__(self, details: str = None):
        super().__init__("PROVIDER_FETCH_ERROR", "외부 AI API 호출 중 오류가 발생했습니다.", details)