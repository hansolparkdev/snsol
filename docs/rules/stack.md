# 기술 스택

이 문서는 프로젝트의 단일 정보 소스(Single Source of Truth)다.
`/setup` 스킬 및 모든 설치·환경 구성 스크립트는 이 문서를 기준으로 동작한다.

---

## 프로젝트 개요

- **서비스**: 개발자 Q&A 커뮤니티 (MVP)
- **구조**: 풀스택 / 단일 레포 / `frontend/`·`backend/` 폴더 분리
- **모노레포 도구**: 사용 안 함
- **팀 규모**: 2-5명

---

## Frontend

| 항목 | 값 |
| --- | --- |
| 프레임워크 | Next.js 15 (App Router) |
| 언어 | TypeScript 5.x |
| UI 라이브러리 | React 19 |
| 패키지 매니저 | pnpm |
| 런타임 | Node.js 22 LTS |
| API 클라이언트 | openapi-fetch |
| 타입 자동 생성 | openapi-typescript |
| 상태/서버 상태 | React Query (TanStack Query) |

## Backend

| 항목 | 값 |
| --- | --- |
| 프레임워크 | FastAPI |
| 언어 | Python 3.12+ |
| 패키지 매니저 | uv |
| ASGI 서버 | Uvicorn |
| ORM | SQLAlchemy 2.0 (async) |
| 마이그레이션 | Alembic |
| 데이터 검증 | Pydantic v2 |

## 데이터베이스

| 항목 | 값 |
| --- | --- |
| RDBMS | PostgreSQL 16+ |
| 검색 | PostgreSQL Full-Text Search (내장) |

## 인증

| 항목 | 값 |
| --- | --- |
| 주 방식 | JWT (Access Token + Refresh Token) |
| OAuth 제공자 | GitHub |
| 토큰 저장 | httpOnly 쿠키 (Access/Refresh 모두) |

## 외부 서비스

| 항목 | 값 |
| --- | --- |
| 이메일 | Resend |

## API

| 항목 | 값 |
| --- | --- |
| 스타일 | REST |
| 스키마 | OpenAPI (FastAPI 자동 생성) |
| 버저닝 | URL Path 기반 (`/api/v1/...`) |

---

## 테스트 도구

### Frontend

| 항목 | 값 |
| --- | --- |
| 단위 프레임워크 | Vitest |
| 컴포넌트 테스트 | React Testing Library |
| 목(Mock) 라이브러리 | `vi.mock` (Vitest 내장) + MSW (API 모킹) |
| 파일 위치 | `frontend/src/__tests__/` (별도 폴더, 소스 구조 미러링) |

### Backend

| 항목 | 값 |
| --- | --- |
| 단위 프레임워크 | pytest |
| async 지원 | pytest-asyncio |
| HTTP 클라이언트 | httpx (`AsyncClient`) |
| 목 라이브러리 | `unittest.mock` (표준) + `pytest-mock` |
| 파일 위치 | `backend/tests/` (최상위, 소스 구조 미러링) |

### E2E

| 항목 | 값 |
| --- | --- |
| 도구 | Playwright |
| 대상 브라우저 | Chromium, Firefox, WebKit |
| 위치 | `e2e/` (프로젝트 루트) |

### 커버리지

- **목표치**: 80%
- **측정 도구**: Vitest coverage (v8) / pytest-cov
- **리포트 형식**: lcov, html

---

## 코드 품질 도구

### Frontend

| 항목 | 값 |
| --- | --- |
| 린터 | ESLint (flat config) + `eslint-config-next` |
| 포맷터 | Prettier |
| 타입 체커 | `tsc --noEmit` |
| Git 훅 | Husky + lint-staged |

### Backend

| 항목 | 값 |
| --- | --- |
| 린터 | Ruff |
| 포맷터 | Ruff format |
| 타입 체커 | mypy (strict) |
| Git 훅 | pre-commit |

### 공통

| 항목 | 값 |
| --- | --- |
| 커밋 메시지 검사 | commitlint (Conventional Commits) |
| 커밋 도구 (선택) | commitizen |

---

## 보안 스캔 도구

| 스코프 | 도구 |
| --- | --- |
| Frontend 의존성 | pnpm audit |
| Frontend CI 자동 감시 | GitHub Dependabot |
| Backend 의존성 | pip-audit |
| Backend 코드 안티패턴 | Bandit |
| 시크릿 누출 감지 | Gitleaks (pre-commit + CI) |

---

## 실행 커맨드

### Frontend (`frontend/` 기준)

| 목적 | 커맨드 |
| --- | --- |
| 의존성 설치 | `pnpm install` |
| 개발 서버 | `pnpm dev` |
| 프로덕션 빌드 | `pnpm build` |
| 프로덕션 실행 | `pnpm start` |
| 린트 | `pnpm lint` |
| 포맷 | `pnpm format` |
| 타입 체크 | `pnpm typecheck` |
| 단위 테스트 | `pnpm test` |
| 커버리지 | `pnpm test:coverage` |
| OpenAPI 타입 생성 | `pnpm gen:api` |
| 의존성 보안 감사 | `pnpm audit` |

### Backend (`backend/` 기준)

| 목적 | 커맨드 |
| --- | --- |
| 의존성 설치 | `uv sync` |
| 개발 서버 | `uv run uvicorn app.main:app --reload` |
| 린트 | `uv run ruff check .` |
| 포맷 | `uv run ruff format .` |
| 타입 체크 | `uv run mypy app` |
| 단위 테스트 | `uv run pytest` |
| 커버리지 | `uv run pytest --cov=app --cov-report=html` |
| DB 마이그레이션 생성 | `uv run alembic revision --autogenerate -m "..."` |
| DB 마이그레이션 적용 | `uv run alembic upgrade head` |
| DB 마이그레이션 롤백 | `uv run alembic downgrade -1` |
| 의존성 보안 감사 | `uv run pip-audit` |
| 코드 안티패턴 스캔 | `uv run bandit -r app` |

### E2E (프로젝트 루트 기준)

| 목적 | 커맨드 |
| --- | --- |
| Playwright 설치 | `pnpm exec playwright install` |
| E2E 실행 | `pnpm exec playwright test` |
| UI 모드 | `pnpm exec playwright test --ui` |

### 공통

| 목적 | 커맨드 |
| --- | --- |
| 시크릿 스캔 | `gitleaks detect --source . --verbose` |
