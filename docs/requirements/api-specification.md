### 1. Chat Stream API

- **Endpoint:** `POST /api/v1/chat/stream`
- **Method:** `POST`
- **Description:** 선택한 AI 모델로부터 실시간 스트리밍 답변을 수신합니다.

### ◼ Request Body (application/json)

```json
{
  "model": "gemini-2.5-flash",
  "message": "안녕하세요, 비동기 스트리밍 구조에 대해 설명해주세요."
}
```

### ◼ Response Header (Success)

```
HTTP/1.1 200 OK
Content-Type:text/event-stream; charset=utf-8
Cache-Control:no-cache
Connection:keep-alive
Transfer-Encoding:chunked
```

### 2. 에러 처리 전략 및 명세 (가장 중요)

스트림 연결 성공 후에는 HTTP 상태 코드를 바꿀 수 없으므로, 모든 에러를 스트림 규격에 통합한다.

### ① [Type A] 스트림 연결 수립 전 에러 (예: 잘못된 Request Payload, 인증 실패 등)

- **HTTP Status:** `400 Bad Request` 또는 `401 Unauthorized`
- **Content-Type:** `application/json`

```json
{
  "error": {
    "code": "INVALID_REQUEST_BODY",
    "message": "필수 파라미터가 누락되었거나 지원하지 않는 모델명입니다.",
    "details": "Field 'model' is required."
  }
}
```

### ② [Type B] 스트림 진행 중 에러 (예: Gemini API 타임아웃, 할당량 초과 등)

- **HTTP Status:** `200 OK` (이미 응답이 시작됨)
- **Content-Type:** `text/event-stream`
- **규칙:** 프론트엔드가 단일화된 파싱 로직을 유지할 수 있도록 `data:`  포맷 내부에 에러 JSON을 직렬화하여 던지고 스트림을 종료합니다.

```
data: 안녕하세요. 답변을 생성하는 중 일  <-- \n\n 없이 갑자기 네트워크 지연/에러 발생
\ndata: {"error": {"code": "PROVIDER_TIMEOUT", "message": "Gemini API 응답 시간이 초과되었습니다."}} \n\n
data: [DONE]\n\n
```

### ②-1. 중단 케이스에 대한 프론트/백 처리

### 1. 백엔드 원칙: 에러 분출 시 반드시 접두사(`\n`) 강제

스트림 중간에 예외가 발생하여 백엔드의 `except` 블록으로 빠질 때, 이전에 가다가 멈춘 청크 데이터와 내보낼 에러 데이터가 한 줄로 엉키지 않도록 **에러 분출 직전 줄바꿈(`\n`)을 먼저 밀어내어 버퍼를 강제로 분리**해 줍니다.

**효과:** 백엔드에서 `\n`을 먼저 던져주면, 프론트엔드가 버퍼를 쪼갤 때 이전 찌꺼기 문자열과 에러 JSON 문자열이 결합되어 파싱 에러(JSON.parse 오류)가 나는 최악의 상황을 방지할 수 있습니다.

### 2. 프론트엔드 원칙: 스트림 강제 종료 시 찌꺼기 버퍼 처리 규칙

프론트엔드 파싱 로직(`ReadableStream` 루프)은 다음과 같은 '버퍼 처리 규칙'을 명세에 등록합니다.

> 💡 **프론트엔드 버퍼 파싱 명세:**
> 
> 1. `buffer.split("\n\n")`로 쪼갠 배열의 **마지막 요소**는 `\n\n`이 아직 안 들어온 불완전한 문자열이므로, 다음 Chunk가 올 때까지 버퍼(남은 문자열 변수)에 저장해 둡니다.
> 2. 만약 다음 Chunk가 오지 않고 **스트림이 그대로 Close(종료)** 되거나 `[DONE]` 없이 끝나버린다면:
>     - **규칙:** 버퍼에 남아있는 찌꺼기 문자열이 `data: {`로 시작하는지 검사합니다.
>     - 만약 에러 JSON의 파편이라면 에러 UI를 띄우고, 단순 텍스트 파편(예: `data: ...중 일`)이라면 그냥 버리거나(Discard) 화면에 마저 렌더링한 후 커넥션을 닫습니다.

### 프론트엔드 파싱 단축 예시 코드 (구현 전략 프리뷰)

```jsx
let responseBuffer = "";

while (true) {
  const { value, done } = await reader.read();
  if (done) {
    // [DONE] 없이 비정상 종료되었을 때 버퍼 처리
    if (responseBuffer.includes('"error"')) {
       // 에러 처리 핸들러 호출
    }
    break;
  }

  responseBuffer += decoder.decode(value, { stream: true });
  const lines = responseBuffer.split("\n\n");

  // 마지막 라인은 불완전하므로 다음 루프를 위해 버퍼에 보관
  responseBuffer = lines.pop() || "";

  for (const line of lines) {
    if (line.startsWith("data: [DONE]")) return;
    if (line.startsWith("data: {")) {
       // 에러 파싱 후 스트림 브레이크
    }
    // 정상 텍스트 출력 로직...
  }
}
```

### ◼ 표준 에러 코드 정의 (Exception Layer용)

1. `INVALID_REQUEST_BODY` (400): 모델명 누락 등 클라이언트 잘못
2. `PROVIDER_AUTHENTICATION_ERROR` (401/500): 외부 API Key 문제
3. `PROVIDER_TIMEOUT` (504): 외부 AI 모델의 응답 지연 (Timeout)
4. `PROVIDER_RATE_LIMIT` (429): API 호출 할당량 초과시