## 1. 프로젝트 개요

### 프로젝트명

**my-ai-assistant**

### 서비스명

**Aiden**

### 서비스 설명

Aiden은 다양한 생성형 AI 모델(OpenAI, Gemini, Claude 등)을 하나의 인터페이스에서 사용할 수 있도록 설계된 멀티 모델 AI 비서 서비스이다.

사용자는 ChatGPT와 유사한 채팅 UI를 통해 자연스럽게 질의응답을 수행할 수 있으며, 백엔드에서는 여러 AI Provider를 유연하게 연결 및 관리할 수 있는 구조를 목표로 한다.

본 프로젝트는 단순한 AI 채팅 서비스 구현을 넘어:

- AI API 연동 경험
- 실시간 스트리밍 처리
- 멀티 모델 아키텍처 설계
- AI 서비스 운영 구조 경험
- 확장 가능한 Backend 구조 설계

를 확보하는 것을 주요 목표로 한다.

---

# 2. 프로젝트 비전

Aiden은 단순한 “AI 채팅 클론”이 아니라:

> “여러 AI 모델을 유연하게 연결하고 활용할 수 있는 개인 AI 플랫폼”
> 

을 지향한다.

장기적으로는:

- AI Assistant
- 업무 보조 AI
- 개발 보조 AI
- 개인 지식 관리
- 기업용 AI 서비스

등으로 확장 가능한 기반 플랫폼을 목표로 한다.

---

# 3. 프로젝트 목표

## 3.1 단기 목표 (MVP)

최소 기능 기반의 AI 채팅 서비스를 빠르게 구현한다.

### 핵심 목표

- 실제 사용 가능한 AI 채팅 서비스 구축
- AI API 연동 경험 확보
- 실시간 스트리밍 UX 구현
- Docker 기반 배포 환경 구성
- 포트폴리오 수준의 완성도 확보

---

## 3.2 장기 목표

멀티 모델 기반 AI 플랫폼으로 확장한다.

### 확장 방향

- 다양한 AI 모델 통합
- 사용자 기능 추가
- AI 설정 관리
- Prompt 시스템 구축
- 대화 저장 및 검색
- AI Workflow 기능
- 기업용 AI 기능 확장

---

# 4. 서비스 핵심 컨셉

## 4.1 멀티 모델 AI 비서

사용자는 하나의 UI에서 다양한 AI 모델을 선택하여 사용할 수 있다.

예상 지원 모델:

- OpenAI
- Gemini
- Claude
- 향후 로컬 LLM(Ollama 등)

---

## 4.2 실시간 스트리밍 UX

ChatGPT 스타일의 스트리밍 응답 UX를 제공한다.

사용자는 AI 응답이 실시간으로 생성되는 경험을 제공받는다.

---

## 4.3 확장 가능한 AI Provider 구조

AI 모델 추가 시 기존 구조 변경을 최소화할 수 있는 Provider 기반 구조를 적용한다.

예시 구조:

```
ChatProvider
 ├── OpenAIProvider
 ├── GeminiProvider
 └── ClaudeProvider
```

이를 통해:

- 유지보수성 향상
- 신규 모델 추가 용이성
- 서비스 확장성 확보

를 목표로 한다.

---

# 5. MVP 범위

## 포함 기능

- AI 채팅 UI
- 단일 모델 연동
- 실시간 스트리밍 응답
- Markdown 렌더링
- 코드 블록 출력
- Docker 기반 실행 환경

---

## 제외 기능 (초기 단계)

초기 MVP에서는 프로젝트 규모 관리를 위해 아래 기능을 제외한다.

- 사용자 인증
- 결제 시스템
- 파일 업로드
- 이미지 생성
- 음성 기능
- RAG
- 벡터DB
- Agent 기능
- 장기 메모리
- Workflow 기능

---

# 6. 기술 스택

## Frontend

- Next.js
- Tailwind CSS
- shadcn/ui

### 역할

- 채팅 UI
- 스트리밍 렌더링
- 사용자 인터랙션
- 모델 선택 UI

---

## AI Backend

- FastAPI

### 역할

- AI API 연동
- 스트리밍 처리
- AI 모델 라우팅
- Prompt 처리
- Provider 관리

---

## Database

- PostgreSQL

### 선정 이유

- JSON 기반 데이터 처리 강점
- AI 메타데이터 저장 적합
- 향후 pgvector 확장 가능
- AI 서비스와 높은 호환성

---

## Infra

- Docker
- Docker Compose

### 향후 고려 기술

- Nginx
- Redis
- Cloudflare
- AWS ECS

---

# 7. 프로젝트 구조

## Monorepo 구조 채택

my-ai-assistant 프로젝트는 하나의 GitHub Repository 내에서 관리한다.

```
my-ai-assistant/
│
├── docs/
│   ├── architecture/
│   ├── api/
│   └── requirements/
│
├── infra/
│   ├── docker/
│   ├── nginx/
│   ├── monitoring/
│   └── terraform/
│
├── services/
│   ├── front/
│   ├── ai/
│   └── core/
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

---

# 8. 디렉토리 구성

## front/

Aiden Frontend 프로젝트

### 담당 영역

- 채팅 UI
- 스트리밍 출력
- 상태 관리
- 사용자 경험(UI/UX)

---

## ai/

Aiden AI Backend 프로젝트

### 담당 영역

- AI 모델 연동
- Provider 관리
- Streaming 처리
- Prompt 처리

---

## core/

향후 Spring 기반 Core Backend 프로젝트

### 예정 역할

- 사용자 관리
- 인증/인가
- 대화 저장
- 운영 기능
- API Gateway 역할

※ MVP 단계에서는 미구현 상태 유지

---

## infra/

인프라 및 배포 관련 설정 관리

예상 포함 항목:

- Docker 설정
- Nginx 설정
- 배포 스크립트
- 운영 환경 설정

---

## docs/

프로젝트 문서 관리

예상 문서:

- Architecture 문서
- API 명세
- 기술 선택 이유
- Roadmap
- Troubleshooting

---

# 9. 개발 전략

## Phase 1 — MVP 구현

목표 기간:

약 3~4주

### 구현 범위

- 채팅 UI
- 단일 AI 모델 연동(Gemini)
- 실시간 스트리밍(SSE, Server-Sent Events)
- 대화 저장 기능(Next.js의 상태 관리나 브라우저의 LocalStorage를 활용)
- Docker 배포
- 실제 사용 가능한 상태 확보

---

## Phase 2 — 멀티 모델 확장

### 추가 예정 기능

- OpenAI 지원
- Claude 지원
- 모델 선택 기능
- 대화 저장 기능 확장(DB)
- Prompt 관리 기능

---

## Phase 3 — 플랫폼 고도화

### 고려 기능

- RAG
- 벡터 검색
- 로컬 LLM
- Agent 기능
- 기업용 AI 기능

---

# 10. 프로젝트 방향성

Aiden은 단순 학습용 프로젝트가 아니라:

> “실제 운영 가능한 AI 서비스”
> 

구축 경험 확보를 목표로 한다.

특히:

- AI 서비스 설계
- 실시간 스트리밍 UX
- 멀티 모델 구조
- AI Backend 아키텍처

역량 확보를 핵심 목표로 한다.

또한 본 프로젝트를 통해:

- AI 개발 역량 강화
- AI 기반 외주 경쟁력 확보
- AI 서비스 포트폴리오 강화

를 장기적으로 달성하는 것을 목표로 한다.