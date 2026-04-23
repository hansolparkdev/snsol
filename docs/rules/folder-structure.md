# 폴더 구조

도메인 중심(Feature-based) 구조를 사용한다.
`frontend/`, `backend/` 는 서로 독립된 프로젝트로, 루트에서 공유하는 도구는 문서와 E2E뿐이다.

---

## 최상위 트리

```
sns/
├── frontend/                Next.js 애플리케이션
├── backend/                 FastAPI 애플리케이션
├── e2e/                     Playwright E2E 테스트
├── docs/                    프로젝트 문서
│   └── rules/               규칙 문서 (이 파일 포함)
├── .claude/                 Claude Code 설정
├── .github/                 GitHub Actions, Dependabot, 이슈/PR 템플릿
├── CLAUDE.md                프로젝트 최상위 에이전트 가이드
└── README.md                프로젝트 소개
```

---

## Frontend 구조

```
frontend/
├── src/
│   ├── app/                 Next.js App Router (페이지·레이아웃·라우트 핸들러 전용)
│   │   ├── (auth)/          라우트 그룹: 로그인·가입 등
│   │   ├── questions/       질문 목록·상세 라우트
│   │   ├── layout.tsx
│   │   └── error.tsx        글로벌 에러 바운더리
│   ├── features/            도메인별 기능 모음
│   │   ├── auth/
│   │   │   ├── components/
│   │   │   ├── hooks/
│   │   │   ├── api/         API 호출 함수 (openapi-fetch 래핑)
│   │   │   └── types.ts
│   │   ├── questions/
│   │   ├── answers/
│   │   ├── tags/
│   │   └── users/
│   ├── entities/            openapi-typescript 생성 결과 및 공용 도메인 타입
│   │   └── api/             생성된 OpenAPI 타입 (자동 생성, 수동 편집 금지)
│   ├── shared/              도메인 중립적 공용 코드
│   │   ├── ui/              재사용 UI 컴포넌트 (Button, Input 등)
│   │   ├── hooks/           공용 훅
│   │   ├── lib/             외부 라이브러리 래핑, 설정
│   │   ├── utils/           순수 유틸 함수
│   │   └── config/          환경 변수 접근자, 상수
│   └── __tests__/           테스트 (src 구조를 미러링)
│       ├── features/
│       └── shared/
├── public/                  정적 자산
├── .env.example
├── next.config.ts
├── tsconfig.json
├── package.json
└── vitest.config.ts
```

### Frontend 배치 규칙

- **페이지 파일(`app/`) 은 얇게 유지한다.** 실제 로직은 `features/<domain>/` 으로 분리한다.
- **`features/<domain>/` 내부는 자기 완결적이어야 한다.** 다른 도메인 폴더를 직접 임포트하지 않는다. 도메인 간 의존이 생기면 `shared/` 또는 `entities/` 로 올린다.
- **`shared/` 는 도메인 지식이 없는 코드만 담는다.** `QuestionCard` 같은 도메인 컴포넌트는 `features/questions/components/` 에 둔다.
- **`entities/api/` 는 `pnpm gen:api` 의 산출물이므로 수동 편집을 금지한다.**
- **테스트 파일명은 `*.test.ts` 또는 `*.test.tsx` 로 한다.** `__tests__/` 폴더 안에서 원본 파일 경로를 그대로 복사한 구조로 배치한다.

---

## Backend 구조

```
backend/
├── app/
│   ├── main.py              FastAPI 애플리케이션 진입점
│   ├── api/                 라우터 집합
│   │   └── v1/
│   │       ├── __init__.py  v1 라우터 등록
│   │       ├── questions.py
│   │       ├── answers.py
│   │       ├── tags.py
│   │       ├── users.py
│   │       └── auth.py
│   ├── domains/             도메인 비즈니스 로직
│   │   ├── questions/
│   │   │   ├── __init__.py
│   │   │   ├── models.py    SQLAlchemy 모델
│   │   │   ├── schemas.py   Pydantic 스키마 (요청/응답)
│   │   │   ├── service.py   유스케이스 계층
│   │   │   ├── repository.py 데이터 접근 계층
│   │   │   └── exceptions.py 도메인 전용 예외
│   │   ├── answers/
│   │   ├── tags/
│   │   ├── users/
│   │   └── auth/
│   ├── core/                애플리케이션 기반
│   │   ├── config.py        설정 (pydantic-settings)
│   │   ├── database.py      엔진·세션 팩토리
│   │   ├── security.py      JWT·비밀번호 해싱
│   │   ├── dependencies.py  공용 FastAPI Depends
│   │   └── exceptions.py    글로벌 예외 핸들러 및 기본 예외 클래스
│   ├── shared/              도메인 중립적 유틸
│   │   ├── logging.py
│   │   ├── email.py         Resend 클라이언트
│   │   └── pagination.py
│   └── __init__.py
├── alembic/
│   ├── versions/            마이그레이션 리비전
│   ├── env.py
│   └── script.py.mako
├── tests/                   pytest 테스트 (app 구조 미러링)
│   ├── api/
│   │   └── v1/
│   ├── domains/
│   ├── conftest.py
│   └── fixtures/
├── .env.example
├── pyproject.toml
├── alembic.ini
└── uv.lock
```

### Backend 배치 규칙

- **라우터(`api/v1/*.py`) 는 얇게 유지한다.** HTTP 처리(요청 파싱, 응답 직렬화, 의존성 주입)만 수행하고 비즈니스 로직은 `domains/<d>/service.py` 로 위임한다.
- **`domains/<d>/` 는 자기 완결적이어야 한다.** 다른 도메인의 내부(`models`, `repository`)를 직접 임포트하지 않고, 필요하면 그 도메인의 `service.py` 공개 함수만 사용한다.
- **`repository.py` 는 DB 접근만, `service.py` 는 비즈니스 규칙만** 담당한다. 두 계층이 섞이지 않는다.
- **도메인 예외는 `domains/<d>/exceptions.py`** 에 정의하고 `core/exceptions.py` 의 기본 예외를 상속한다. 글로벌 핸들러가 이를 통일된 JSON 에러 포맷으로 변환한다.
- **`core/` 는 도메인에 의존하지 않는다.** 역방향 의존(도메인 → core) 만 허용한다.
- **테스트 파일명은 `test_*.py`** 로 한다. `tests/` 폴더 구조는 `app/` 폴더 구조를 미러링한다.
- **Alembic 리비전 파일은 수동 편집을 최소화한다.** `--autogenerate` 로 생성하고, 생성된 SQL이 의도와 맞는지 검토한 뒤 커밋한다.

---

## E2E 구조

```
e2e/
├── tests/                   시나리오별 테스트 파일
│   ├── auth.spec.ts
│   ├── questions.spec.ts
│   └── answers.spec.ts
├── fixtures/                Playwright 픽스처
├── helpers/                 공용 헬퍼
├── playwright.config.ts
└── package.json
```

### E2E 배치 규칙

- **테스트 파일은 핵심 사용자 플로우 단위로 작성한다.** 단위 기능 검증은 E2E에 넣지 않는다.
- **테스트 데이터는 백엔드 테스트 엔드포인트 또는 DB 시드로 준비한다.** 실제 이메일 발송 같은 외부 서비스 호출은 모킹한다.

---

## 파일 배치 결정 가이드

| 작성하려는 파일 | 배치 위치 |
| --- | --- |
| 특정 도메인 UI 컴포넌트 (예: 질문 카드) | `frontend/src/features/<domain>/components/` |
| 도메인 독립적 UI 컴포넌트 (예: 버튼) | `frontend/src/shared/ui/` |
| 도메인 API 호출 함수 | `frontend/src/features/<domain>/api/` |
| OpenAPI 자동 생성 타입 | `frontend/src/entities/api/` (수동 편집 금지) |
| 특정 도메인 훅 | `frontend/src/features/<domain>/hooks/` |
| 범용 훅 | `frontend/src/shared/hooks/` |
| Next.js 라우트/레이아웃 | `frontend/src/app/` |
| FastAPI 라우터 | `backend/app/api/v1/<domain>.py` |
| SQLAlchemy 모델 | `backend/app/domains/<domain>/models.py` |
| Pydantic 스키마 | `backend/app/domains/<domain>/schemas.py` |
| 비즈니스 로직 | `backend/app/domains/<domain>/service.py` |
| DB 접근 로직 | `backend/app/domains/<domain>/repository.py` |
| 도메인 예외 | `backend/app/domains/<domain>/exceptions.py` |
| 설정·DB·보안 | `backend/app/core/` |
| 범용 유틸 (백) | `backend/app/shared/` |
| 프론트 단위 테스트 | `frontend/src/__tests__/` (소스 미러링) |
| 백엔드 단위 테스트 | `backend/tests/` (소스 미러링) |
| E2E 시나리오 | `e2e/tests/` |
