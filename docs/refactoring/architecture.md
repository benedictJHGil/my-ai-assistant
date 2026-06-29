## 아키텍처 기술 부채 및 리팩토링 노트 (Refactoring Todo)

### 1. 스트림 에러 처리 방식 일원화 (Phase 3 진행 예정)
- **현재 상황:** 스트림 중간 에러 발생 시 `main.py` 엔드포인트의 `except` 블록에서 직접 문자열(`yield f"data: ... "`)을 분출하는 방식과, `StreamChunk(error=...)` 모델 구조가 혼재되어 있음.
- **개선 방향:** 코드 일관성과 파싱 규격 단일화를 위해, Phase 3 리팩토링 시 모든 스트림 내 예외 상황도 `StreamChunk(error={"code": ..., "message": ...})` 객체를 생성하여 라우터로 넘겨주고, 직렬화는 오직 `chunk.to_stream_format()`만 거치도록 엔진 구조를 일원화할 것.