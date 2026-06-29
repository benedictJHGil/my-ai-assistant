import logging
from fastapi import FastAPI
from app.core.settings import settings
from app.api.chat import router as chat_router  # 정식 라우터 임포트

# 표준 로깅 스펙 초기화
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI(title="Aiden AI Backend MVP", version="0.1.0")

# 정식 버전의 스트리밍 API 라우터 등록
app.include_router(chat_router)

@app.get("/health")
async def health_check():
    api_key_loaded = bool(settings.GEMINI_API_KEY)
    return {"status": "healthy", "api_key_loaded": api_key_loaded}