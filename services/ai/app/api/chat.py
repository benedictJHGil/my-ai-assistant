import logging
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from app.providers.factory import provider_factory
from app.providers.base import StreamChunk
from app.providers.exceptions import BaseProviderException

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/chat", tags=["chat"])

class ChatStreamRequest(BaseModel):
    """클라이언트 스트리밍 요청 규격"""
    model: str = Field(..., example="gemini-2.5-flash")
    message: str = Field(..., example="안녕, 반가워!")


@router.post("/stream")
async def chat_stream_endpoint(request_body: ChatStreamRequest, request: Request):
    logger.info(f"스트리밍 API 요청 수신 - 모델: {request_body.model}")

    try:
        # 모델 검증 및 프로바이더 로딩 (스트림 시작 전 동기적 차단)
        provider = provider_factory.get_provider(request_body.model)
    except BaseProviderException as e:
        # 초기 부트업 단계에서 사전에 정의된 비즈니스 예외는 400 에러 처리
        raise HTTPException(status_code=400, detail={"code": e.code, "message": e.message})

    # FastAPI StreamingResponse에 주입할 내부 비동기 제너레이터 선언
    async def event_generator():
        try:
            # 비동기 Generator 구동
            async for chunk in provider.stream_chat(message=request_body.message, model_name=request_body.model):
                
                # 클라이언트가 도중에 탭을 닫거나 연결을 끊었는지 감지 (비용 방어)
                if await request.is_disconnected():
                    logger.info("클라이언트 연결 종료 감지 - Gemini 스트림 강제 중단")
                    break
                
                # 디버깅을 위한 청크 단위 출력 추적 로깅
                logger.debug(f"Streaming chunk relay: {chunk.content}")
                
                # Endpoint에서 최종 string 규격(to_stream_format)으로 직렬화하여 송출
                yield chunk.to_stream_format()

        except BaseProviderException as e:
            logger.error(f"스트림 중계 중 비즈니스 예외 발생: {e.message}", exc_info=True)
            # 앞서 보낸 미완성 chunk 뒤에 붙어 파싱이 깨지지 않도록
            # to_stream_format() 내부에서 JSON 직접 포맷팅 제거 및 \n 가드 유지
            error_chunk = StreamChunk(error={"code": e.code, "message": e.message})
            yield error_chunk.to_stream_format()
            
        except Exception as e:
            logger.error(f"스트림 중계 중 시스템 예외 발생: {str(e)}", exc_info=True)
            error_chunk = StreamChunk(error={"code": "SYSTEM_ERROR", "message": "서버 내부 오류가 발생했습니다."})
            yield error_chunk.to_stream_format()

    # text/event-stream 헤더를 명시하여 브라우저와 curl에 버퍼링 없이 즉각 Flush 하도록 강제
    # 버퍼링 현상을 원천 차단하기 위한 필수 Reverse Proxy 우회 헤더 배치
    return StreamingResponse(
        event_generator(), 
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # Nginx 버퍼링 방지 핵심 키
        }
    )