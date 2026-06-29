# Aiden - Personal AI Assistant

> **여러 생성형 AI를 하나의 인터페이스에서 활용할 수 있는 멀티 모델 AI 비서 플랫폼**

Aiden은 OpenAI, Gemini, Claude 등 다양한 생성형 AI 모델을 하나의 서비스에서 사용할 수 있도록 설계된 개인 AI 비서 프로젝트입니다.

단순한 AI 채팅 서비스를 구현하는 것이 아니라, **AI Provider를 유연하게 확장할 수 있는 백엔드 구조와 실제 운영 가능한 AI 서비스 아키텍처를 구축하는 것**을 목표로 합니다.

---

# 프로젝트 소개

Aiden은 ChatGPT와 같은 사용자 경험을 제공하면서도, 특정 AI 모델에 종속되지 않는 **멀티 모델 AI 플랫폼**을 지향합니다.

사용자는 하나의 채팅 UI에서 원하는 AI 모델을 선택하여 사용할 수 있으며, 백엔드에서는 Provider 기반 구조를 통해 AI 모델을 손쉽게 추가하거나 교체할 수 있습니다.

장기적으로는 단순한 AI 채팅을 넘어 다음과 같은 기능으로 확장할 예정입니다.

* AI Assistant
* 업무 보조 AI
* 개발 보조 AI
* 개인 지식 관리(PKM)
* 기업용 AI 서비스

---

# 프로젝트 목표

## 단기 목표 (MVP)

* ChatGPT 스타일의 AI 채팅 서비스 구현
* Gemini API 연동
* 실시간 스트리밍 응답(SSE)
* Docker 기반 실행 환경 구축
* 포트폴리오 수준의 완성도 확보

## 장기 목표

* OpenAI / Gemini / Claude 통합
* Provider 기반 AI 아키텍처
* 사용자 인증 및 계정 관리
* Prompt 관리 시스템
* 대화 저장 및 검색
* Workflow 기반 AI 기능
* 기업 환경을 고려한 AI 플랫폼 구축

---

# 시스템 아키텍처

```text
                ┌──────────────────────┐
                │      Next.js UI      │
                └──────────┬───────────┘
                           │
                    REST API / SSE
                           │
                ┌──────────▼───────────┐
                │       FastAPI        │
                │     AI Backend       │
                └──────────┬───────────┘
                           │
          ┌────────────────┼────────────────┐
          │                │                │
     OpenAI API       Gemini API      Claude API
          │                │                │
          └────────────────┴────────────────┘
                           │
                  (향후 Spring Core)
             인증 / 사용자 / 대화 관리
```

---

# 주요 특징

## 멀티 AI 모델 지원

하나의 인터페이스에서 다양한 AI 모델을 선택하여 사용할 수 있도록 설계되었습니다.

예정 Provider

* OpenAI
* Gemini
* Claude
* Ollama(예정)

---

## 실시간 스트리밍 응답

AI가 생성하는 답변을 실시간으로 출력하여 자연스러운 대화 경험을 제공합니다.

* Server-Sent Events(SSE)
* Streaming Response

---

## Provider 기반 구조

새로운 AI 모델이 추가되더라도 기존 코드를 거의 수정하지 않고 확장할 수 있도록 설계합니다.

```text
ChatProvider
 ├── OpenAIProvider
 ├── GeminiProvider
 ├── ClaudeProvider
 └── ...
```

---

## 확장 가능한 아키텍처

AI Provider와 비즈니스 로직을 분리하여 유지보수성과 확장성을 높입니다.

---

# 기술 스택

## Frontend

* Next.js
* React
* Tailwind CSS
* shadcn/ui

## AI Backend

* Python
* FastAPI
* Server-Sent Events(SSE)

## Backend (예정)

* Java
* Spring Boot
* Spring Security
* JPA

## Database

* PostgreSQL

## Infrastructure

* Docker
* Docker Compose

향후 적용 예정

* Nginx
* Redis
* AWS ECS
* Cloudflare

---

# 프로젝트 구조

```text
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

# 개발 로드맵

## Phase 1 - MVP

* [x] 프로젝트 기획
* [x] 프로젝트 구조 설계
* [ ] Next.js 채팅 UI
* [x] Gemini API 연동
* [x] 실시간 스트리밍
* [ ] Markdown 렌더링
* [x] Docker 환경 구성

## Phase 2 - Multi Model

* [ ] OpenAI 지원
* [ ] Claude 지원
* [ ] 모델 선택 기능
* [ ] 대화 저장(DB)
* [ ] Prompt 관리

## Phase 3 - Platform

* [ ] 사용자 인증
* [ ] 장기 메모리
* [ ] AI Workflow
* [ ] RAG
* [ ] Vector Search
* [ ] Local LLM
* [ ] Agent 기능

---

# 개발 철학

Aiden은 단순히 AI API를 호출하는 프로젝트가 아니라, **실제 서비스 운영을 고려한 AI 플랫폼 구축 경험**을 목표로 합니다.

프로젝트를 통해 다음과 같은 역량을 확보하는 것을 지향합니다.

* AI 서비스 설계
* 멀티 모델 아키텍처 설계
* 실시간 스트리밍 처리
* 확장 가능한 Backend 설계
* Docker 기반 운영 환경 구축

---

# 문서

프로젝트의 상세 설계 문서는 `docs` 디렉터리에서 확인할 수 있습니다.

* Architecture
* API Specification
* Requirements
* Roadmap
* Troubleshooting

---

# 👨‍💻 Author

**uniquehan**

> Backend Developer | Full Stack Engineer

*"어제의 호기심이 오늘의 경험이 되고, 내일의 지식이 된다."*
