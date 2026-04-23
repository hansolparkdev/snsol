# 코드 컨벤션

네이밍, 임포트 순서, 린터/포맷터 기준을 정의한다.
코드 예시는 포함하지 않는다. 규칙을 따르는 방법은 린터·포맷터 설정으로 강제된다.

---

## 네이밍 규칙

### Frontend (TypeScript / TSX)

| 대상 | 규칙 |
| --- | --- |
| 지역/전역 변수 | `camelCase` |
| 함수/메서드 | `camelCase` |
| React 훅 | `camelCase` 이며 반드시 `use` 로 시작 |
| React 컴포넌트 | `PascalCase` |
| 클래스 | `PascalCase` |
| 타입/인터페이스 | `PascalCase` |
| 제네릭 타입 파라미터 | 단일 대문자 또는 `PascalCase` 접두 `T` |
| Enum 멤버 | `PascalCase` |
| 상수 (진짜 불변값) | `UPPER_SNAKE_CASE` |
| 환경 변수 | `UPPER_SNAKE_CASE` |
| 파일명 (컴포넌트) | `PascalCase.tsx` |
| 파일명 (훅/유틸/일반 ts) | `kebab-case.ts` |
| 폴더명 | `kebab-case` |
| Boolean 변수/함수 반환 | `is`, `has`, `can`, `should` 접두 |

### Backend (Python / PEP 8)

| 대상 | 규칙 |
| --- | --- |
| 지역/전역 변수 | `snake_case` |
| 함수/메서드 | `snake_case` |
| 클래스 | `PascalCase` |
| Pydantic 스키마 | `PascalCase` |
| SQLAlchemy 모델 | `PascalCase` (단수형) |
| 상수 | `UPPER_SNAKE_CASE` |
| 환경 변수 | `UPPER_SNAKE_CASE` |
| 모듈/파일명 | `snake_case.py` |
| 패키지/폴더명 | `snake_case` |
| Private 멤버 | 단일 `_` 접두 |
| Dunder | `__name__` 형식, 프로젝트에서 직접 정의하지 않음 |

### DB (PostgreSQL)

| 대상 | 규칙 |
| --- | --- |
| 테이블명 | `snake_case`, 복수형 (예: `questions`) |
| 컬럼명 | `snake_case` |
| 외래 키 컬럼 | `<참조테이블단수>_id` |
| 인덱스 | `ix_<table>_<columns>` |
| 유니크 제약 | `uq_<table>_<columns>` |
| 외래 키 제약 | `fk_<table>_<ref_table>` |

### API 엔드포인트 (REST)

| 대상 | 규칙 |
| --- | --- |
| 경로 세그먼트 | `kebab-case` |
| 리소스명 | 복수형 명사 |
| 쿼리 파라미터 | `snake_case` |
| JSON 필드 | `snake_case` (백엔드와 일치, 프론트는 openapi-typescript 자동 생성 타입 사용) |

---

## 임포트 순서

### Frontend

1. 외부 패키지 (`react`, `next`, 기타 node_modules)
2. 절대 경로 alias (`@/shared/...`, `@/features/...`, `@/entities/...`)
3. 상대 경로 (`../`, `./`)
4. 타입만 가져오는 import (`import type { ... }`) 는 같은 그룹 내에서 마지막
5. 각 그룹 사이에 빈 줄 1개
6. 그룹 내부는 알파벳 순
7. 사이드이펙트 import (`import './styles.css'`) 는 파일 최상단에 별도 배치

ESLint `import/order` 규칙으로 강제한다.

### Backend

1. 표준 라이브러리
2. 서드파티 패키지
3. 로컬 애플리케이션 (`app.` 하위)
4. 각 그룹 사이에 빈 줄 1개
5. 그룹 내부는 알파벳 순

Ruff의 `I` (isort) 룰로 강제한다.

---

## 린터 / 포맷터 기준

### Frontend

- **Prettier**
  - `printWidth: 100`
  - `tabWidth: 2`
  - `semi: true`
  - `singleQuote: true`
  - `trailingComma: "all"`
  - `arrowParens: "always"`
- **ESLint**
  - `eslint-config-next` 확장
  - `@typescript-eslint/recommended-type-checked` 확장
  - `no-unused-vars`, `no-console` (warn)
  - `import/order` 적용
- **TypeScript**
  - `strict: true`
  - `noUncheckedIndexedAccess: true`
  - `noImplicitOverride: true`

### Backend

- **Ruff** (lint + format 통합)
  - `line-length: 100`
  - 활성 룰셋: `E`, `F`, `I`, `B`, `UP`, `SIM`, `N`, `ASYNC`
  - `target-version: "py312"`
- **mypy**
  - `strict = true`
  - `disallow_any_generics = true`
  - `warn_unused_ignores = true`

---

## 공통 규칙

- 파일 끝에 빈 줄 1개를 유지한다.
- 트레일링 공백을 남기지 않는다.
- 들여쓰기는 TypeScript/JSON 2 spaces, Python/Markdown 4 spaces를 사용한다.
- 한 파일은 한 가지 책임만 가진다. 여러 컴포넌트·클래스를 섞지 않는다.
- 커밋 전 린터·포맷터·타입 체커가 모두 통과해야 한다. 린터 실패를 `// eslint-disable` 이나 `# noqa` 로 우회하지 않는다. 우회가 불가피하면 사유를 같은 줄 주석으로 남긴다.
