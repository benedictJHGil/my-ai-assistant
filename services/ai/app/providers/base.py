import json
from abc import ABC, abstractmethod
from typing import AsyncGenerator, Any
from pydantic import BaseModel

class StreamChunk(BaseModel):
    """내부 데이터 흐름을 규격화하는 순수 데이터 청크 객체"""
    content: str = ""
    done: bool = False
    error: dict[str, Any] | None = None  # 스트림 에러 규격을 위한 확장 필드

    def to_stream_format(self) -> str:
        """가짜 SSE 포맷 직렬화 규격 관리 (엔드포인트 레이어 전담)"""
        if self.done:
            return "data: [DONE]\n\n"
        if self.error:
            # 에러 객체가 존재할 경우 JSON 포맷으로 변환하여 반환
            return f"\ndata: {json.dumps({'error': self.error}, ensure_ascii=False)}\n\n"
        return f"data: {self.content}\n\n"


class ChatProvider(ABC):
    """새로운 AI 모델의 유연한 확장을 위한 최상위 추상 인터페이스"""

    @abstractmethod
    async def stream_chat(
        self,
        message: str,
        model_name: str) -> AsyncGenerator[StreamChunk, None]:
        pass