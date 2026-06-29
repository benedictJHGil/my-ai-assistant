FROM python:3.11-slim

WORKDIR /workspace

# 파이썬 환경 최적화 설정
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# 빌드 캐시 최적화
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 애플리케이션 소스 복사
COPY . .

# 개발 환경용 실행 명령 (추후 운영 환경 배포 시에는 --reload를 제거한 Dockerfile.prod 분리)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]