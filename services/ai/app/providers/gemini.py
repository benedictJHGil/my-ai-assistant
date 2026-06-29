import logging
from typing import AsyncGenerator
from google import genai
from google.genai import errors

from app.providers.base import ChatProvider, StreamChunk
from app.providers.exceptions import (
    ProviderFetchException,
    ProviderRateLimitException
)

logger = logging.getLogger(__name__)

class GeminiProvider(ChatProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
        # 신형 google-genai SDK 비동기 클라이언트 초기화
        self.client = genai.Client(api_key=self.api_key)

    async def stream_chat(
        self, 
        message: str, 
        model_name: str
    ) -> AsyncGenerator[StreamChunk, None]:

        logger.info(f"Gemini 비동기 스트림 호출 시작 (모델: {model_name})")

        try:
            # 신형 SDK의 핵심 비동기 스트리밍 메서드 호출 (aio = Async IO)
            # SDK 버전별 coroutine/async iterator 반환 차이 방어 확인 포인트
            # 만약 TypeError 발생 시 아래 라인의 'await'를 제거해야 할 수 있음 (현재 최신 스펙 기준 유지)
            response_stream = self.client.aio.models.generate_content_stream(
                model=model_name,
                contents=message
            )
            
            # response_stream의 실제 객체 타입을 로그로 찍어 TypeError 경고를 사전 모니터링
            logger.info(f"Response Stream 객체 타입: {type(response_stream)}")

            # 구글이 던져주는 날것의 response_stream을 비동기 루프로 순회
            async for raw_chunk in response_stream:
                # 로그 폭발 방지를 위해 날것의 페이로드는 DEBUG 레벨로 격리
                logger.debug(f"== [RAW GEMINI CHUNK DETECTED] ==\n{repr(raw_chunk)}")

                # AttributeError 방지를 위해 getattr 안전 접근 및 한글 분출 단위(Granularity) 분석 포인트
                chunk_text = getattr(raw_chunk, "text", None)
                
                # 빈 청크 발생 시 무음 스킵하지 않고 디버그 로그를 남겨 흐름 추적성 확보
                if not chunk_text:
                    logger.debug("Gemini 빈 청크(메타데이터 등) 감지 - skip")
                    continue

                # 메타데이터나 빈 델타 청크가 프론트엔드로 흘러가지 않도록 필터링
                logger.info(f"발출 청크 텍스트 (Granularity 확인용): '{chunk_text}'")
                # 순수 데이터 청크 객체 생성 후 yield
                yield StreamChunk(content=chunk_text)

            # 정상 흐름 완료 시점에 명확하게 종료 플래그를 yield 합니다.
            logger.info("Gemini 정상 응답 완료 - done=True 송출")
            yield StreamChunk(done=True)

        except errors.APIError as e:
            # 구글 API 내부 에러 및 할당량 초과(429) 핸들링
            logger.error(f"Gemini API 에러 발생: {e.message} (Status Code: {e.code})", exc_info=True)
            if e.code == 429:
                raise ProviderRateLimitException(details=e.message)
            raise ProviderFetchException(details=e.message)

        except Exception as e:
            # 네트워크 타임아웃 등 기타 에러 포획 및 상위 레이어 전파
            logger.error(f"Gemini 연동 중 예외 발생: {str(e)}", exc_info=True)
            raise ProviderFetchException(details=str(e))

        finally:
            # 커넥션 라이프사이클 추적을 위한 로깅을 작성합니다.
            logger.info("Gemini 비동기 스트림 제너레이터 블록 통과 완료 (자원 정리 및 종료 로깅)")