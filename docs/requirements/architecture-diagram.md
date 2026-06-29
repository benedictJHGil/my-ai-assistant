### 1. 시스템 구성도 (System Architecture)

- **보완 포인트:** 향후 Spring 기반 비즈니스 레이어와 AI 백엔드 레이어의 책임 분리(Future 영역)를 점선 형태로 미리 명시했습니다.

```
+-----------------------------------------------------------------------------------+
|                                  1. Client Layer                                  |
|  [Browser] ---> Next.js UI (Tailwind CSS, shadcn/ui)                              |
+---------------------------------------------------------|-------------------------+
                                                          | POST /api/v1/chat/stream
                                                          v (Transfer-Encoding: chunked)
+-----------------------------------------------------------------------------------+
|                                 2. AI Backend Layer                               |
|  FastAPI (Async Web Server / Uvicorn)                                             |
|   ├── [API Router] : main.py                                                      |
|   │     └── StreamingResponse (Async Generator relay & Stream serialization) *핵심 |
|   └── [Core Logic] : ProviderFactory (모델 라우팅 및 인스턴스 싱글톤 관리)        |
+---------------------------------------------------------|-------------------------+
                                                          | ChatProvider Interface
                                                          v (AsyncGenerator)
+-----------------------------------------------------------------------------------+
|                               3. AI Provider Layer                                |
|   ├── GeminiProvider (google-genai Client.aio)                                    |
|   └── [Future] OpenAIProvider / ClaudeProvider                                    |
+---------------------------------------------------------|-------------------------+
                                                          | HTTP / TLS (Async IO)
                                                          v
+-----------------------------------------------------------------------------------+
|                               4. External AI APIs                                 |
|  [Google Gemini API] / [OpenAI API] / [Anthropic API]                             |
+-----------------------------------------------------------------------------------+
                                                          :
       . . . . . . . . . . . . . . . . . . . . . . . . .  : (장기 확장 계획)
       :  [Future] 5. Core Backend Layer (Spring Boot)  < :
       :   - Authentication & User Management             :
       :   - Conversation Persistence (PostgreSQL DB)     :
       :   - API Gateway / Rate Limiting                  :
       : . . . . . . . . . . . . . . . . . . . . . . . . .:
```

### 2. 스트리밍 시퀀스 다이어그램 (Streaming Sequence Diagram)

- **보완 포인트:** 정상 흐름(Happy Path)과 함께, Gemini API 장애 발생 시 "내부 표준 예외로 변환되어 가짜 SSE 스트림 규격으로 프론트에 안전하게 전달되는 Error Flow"를 하단에 명시적으로 추가했습니다.

```
User           Next.js Front            FastAPI Router          Provider Factory         Gemini API
 |                   |                        |                        |                     |
 |--- 1. 입력 전송 ->|                        |                        |                     |
 |                   |--- 2. POST (Stream) -->|                        |                     |
 |                   |       Request Payload  |--- 3. get_provider() ->|                     |
 |                   |                        |<- 4. GeminiProvider ---|                     |
 |                   |                        |                                              |
 |                   |                        |--- 5. stream_chat() (Async Generator) ------>|
 |                   |                        |<================ 6. Establish Stream ========|
 |                   |                        |                                              |
 |                   |                        |==============================================|
 |                   |                        | [CASE A: Normal Flow (Happy Path)]           |
 |                   |                        |----------------------------------------------|
 |                   |                        |-- 7. yield StreamChunk(content="A") -------->|
 |                   |<-- 8. data: A\n\n -----|                                              |
 |<- 9. UI 반영(A) --|                        |                                              |
 |                   |                        |-- 10. yield StreamChunk(done=True) --------->|
 |                   |<-- 11. data: [DONE]\n\n|                                              |
 |                   |-- 12. 커넥션 종료 ---->|                                              |
 |                   |                        |                                              |
 |                   |                        |==============================================|
 |                   |                        | [CASE B: Error Flow (Exception Relay)]       |
 |                   |                        |----------------------------------------------|
 |                   |                        |                               X-- HTTP 504 --|
 |                   |                        |<-- 13. Raise Exception ---------- (Timeout)  |
 |                   |                        |    (e.g., Read Timeout)                      |
 |                   |                        |<-- 14. Catch & Wrap Exception ---------------|
 |                   |                        |    (ProviderTimeoutException 발생)           |
 |                   |<-- 15. data: {"error": {"code": "PROVIDER_TIMEOUT", ...}}\n\n --------|
 |                   |<-- 16. data: [DONE]\n\n|                                              |
 |<- 17. 에러 UI ----|                        |                                              |
```

### 3. Provider 클래스 관계도 (Provider Class Diagram)

- **보완 포인트:** `GeminiProvider`와 `StreamChunk` 간의 의존 책임 관계(`yields`)를 명확한 화살표 관계로 도식화하여 비동기 제너레이터의 반환 구조를 한눈에 알아볼 수 있게 했습니다.

```
                     +---------------------------+
                     |    <<Abstract Class>>     |
                     |       ChatProvider        |
                     +---------------------------+
                     | + stream_chat() : AsyncGen|
                     +--------------▲------------+
                                    |
                                    | (Inherits)
                                    |
                     +--------------+------------+
                     |      GeminiProvider       |
                     +---------------------------+
                     | - api_key: str            |
                     | + stream_chat()           |
                     +--------------+------------+
                                    |
                                    | (yields)
                                    v
+----------------------------+             +----------------------------+
|      ProviderFactory       |             |        StreamChunk         |
+----------------------------+             +----------------------------+
| - MODEL_PROVIDER_MAP: dict |             | + content: str = ""        |
| - _providers: dict         |             | + done: bool = False       |
+----------------------------+             +----------------------------+
| + get_provider()           |             | + to_stream_format() : str |
+----------------------------+             +----------------------------+
```