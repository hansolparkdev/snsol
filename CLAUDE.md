# CLAUDE.md

이 파일은 Claude Code(및 하위 에이전트)가 본 저장소에서 작업할 때 따르는 최상위 가이드다.

---

## 프로젝트 개요

- **서비스**: 개발자 Q&A 커뮤니티 (Stack Overflow 스타일, MVP 기본 기능)
- **구조**: 단일 저장소 / 풀스택 / `frontend/` + `backend/` 폴더 분리 (모노레포 도구 미사용)
- **팀 규모**: 2-5명

### 스택 요약

- **Frontend**: Next.js 15 (App Router) + TypeScript + React 19 / 패키지 매니저 pnpm
  - API 클라이언트: `openapi-fetch` + `openapi-typescript` (FastAPI OpenAPI 스키마 기반 타입 자동 생성)
  - 상태: React Query
- **Backend**: FastAPI + Python 3.12 / 패키지 매니저 uv
  - ORM: SQLAlchemy 2.0 (async) + Alembic
  - 데이터 검증: Pydantic v2
- **DB**: PostgreSQL 16+
- **인증**: JWT (Access + Refresh, httpOnly 쿠키) + GitHub OAuth
- **외부 서비스**: Resend (이메일)
- **API 스타일**: REST + OpenAPI, URL 버저닝 (`/api/v1/...`)
- **폴더 전략**: 도메인 중심(Feature-based)
- **테스트**: Vitest / pytest / Playwright — 커버리지 목표 80%
- **보안 스캔**: pnpm audit + Dependabot / pip-audit + Bandit / Gitleaks
- **브랜치 전략**: GitHub Flow — `main` 보호, PR 필수, Squash merge
- **커밋 컨벤션**: Conventional Commits (commitlint 강제)

상세 항목은 `docs/rules/stack.md` 를 참조한다. **`docs/rules/stack.md` 가 설치·환경 구성의 단일 정보 소스이며**, `/setup` 은 이 문서를 기준으로 동작한다.

---

## 브랜치 규칙 (중요)

- **`main` 브랜치에서 직접 작업하지 않는다.** 모든 변경은 전용 브랜치에서 진행한다.
- 에이전트(Claude Code 포함)가 변경을 만들기 전, 현재 브랜치가 `main` 이면 **반드시 먼저 feature 브랜치를 생성**한다:
  - 명명 규칙: `<type>/<short-kebab-description>` (예: `feat/question-voting`, `fix/auth-token-expiry`).
  - `<type>` 는 Conventional Commits의 type 집합과 동일하다.
- 작업 완료 후 PR로 머지한다. **force push 금지**(피처 브랜치에 한해 `--force-with-lease` 는 허용).
- 상세한 규칙은 `docs/rules/workflow.md` 참조.

---

## 규칙 문서 참조 안내

모든 규칙은 `docs/rules/` 에 있다. 에이전트는 작업 전 관련 문서를 반드시 확인한다.

| 문서 | 다루는 내용 |
| --- | --- |
| [`docs/rules/stack.md`](docs/rules/stack.md) | 기술 스택·패키지 매니저·실행 커맨드 (설치/환경의 단일 정보 소스) |
| [`docs/rules/folder-structure.md`](docs/rules/folder-structure.md) | 폴더 트리와 파일 배치 규칙 |
| [`docs/rules/conventions.md`](docs/rules/conventions.md) | 네이밍·임포트 순서·린터/포맷터 기준 |
| [`docs/rules/forbidden-patterns.md`](docs/rules/forbidden-patterns.md) | 금지 패턴 목록과 이유 |
| [`docs/rules/testing.md`](docs/rules/testing.md) | 단위·통합·E2E 테스트 전략 |
| [`docs/rules/security.md`](docs/rules/security.md) | OWASP Top 10 기반 보안 체크포인트 |
| [`docs/rules/api-contract.md`](docs/rules/api-contract.md) | REST API 응답/에러 포맷, 상태코드 사용 기준 |
| [`docs/rules/workflow.md`](docs/rules/workflow.md) | 브랜치 전략·커밋 컨벤션 |
| [`docs/rules/agent-base.md`](docs/rules/agent-base.md) | 작업 완료 체크리스트·보고 형식·learning.md 작성 규칙 |
| [`docs/rules/learning.md`](docs/rules/learning.md) | 비자명한 교훈 누적 로그 |

### 에이전트 작업 원칙

- 요청된 작업을 시작하기 전에 관련 규칙 문서를 훑는다. 규칙 위반이 예상되면 사용자에게 먼저 확인한다.
- 규칙이 모호하거나 충돌하면 **작업을 멈추고 질문**한다. 독단적으로 해석해 진행하지 않는다.
- 규칙 자체를 수정해야 하면 **별도 PR** 로 분리한다(기능 변경과 규칙 변경을 섞지 않음).
- 작업 범위를 임의로 확장하지 않는다. 부수적 이슈는 별도 항목으로 처리한다.
- 복구 불가능한 작업(`git reset --hard`, `rm -rf`, DB 드롭, force push 등)은 반드시 사전 승인을 받는다.
- 작업 완료 시 `docs/rules/agent-base.md` 의 체크리스트와 보고 형식을 따른다.

---

## 다음 단계

프로젝트는 아직 설치 전 상태다. 실제 코드 구조·의존성·설정 파일은 `/setup` 을 실행해 생성한다.
