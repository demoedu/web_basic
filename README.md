# web_basic

FastAPI 서버와 HTML 클라이언트 예제

## 프로젝트 구조

```
.
├── server.py      # FastAPI 서버
├── index.html     # 테스트 클라이언트
└── pyproject.toml # uv 프로젝트 설정
```

## 설치

```bash
# 가상환경 생성
uv venv

# 의존성 설치
uv add fastapi uvicorn
```

## 실행

```bash
# 서버 실행
uv run python server.py
```

서버가 http://localhost:8000 에서 실행됩니다.

## API 엔드포인트

- `GET /` - Hello World 메시지
- `GET /api/data` - 샘플 데이터 반환
- `POST /api/echo` - 요청 데이터를 그대로 반환

## 테스트

브라우저에서 `index.html` 파일을 열고 버튼을 클릭하여 각 API를 테스트할 수 있습니다.
