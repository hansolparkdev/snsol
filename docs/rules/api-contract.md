# API 계약

Backend(FastAPI)가 제공하고 Frontend(Next.js)가 소비하는 REST API 의 표준을 정의한다.
FastAPI가 생성하는 OpenAPI 스키마(`/openapi.json`)가 유일한 진실의 원천이며,
Frontend는 `openapi-typescript` 로 타입을 자동 생성해 사용한다.

---

## URL / 버저닝

- 모든 API는 `/api/v<major>` 하위에 둔다. 현재 버전은 `v1`.
- 경로 세그먼트는 `kebab-case`, 리소스명은 복수형 명사.
- 중첩 리소스는 2단계까지 허용한다(예: `/questions/{id}/answers`).
- 하위 리소스 고유 ID가 있으면 중첩하지 않고 평탄한 경로를 쓴다(예: `/answers/{id}`).

---

## HTTP 메서드와 용도

| 메서드 | 용도 | 본문 | 멱등성 |
| --- | --- | --- | --- |
| `GET` | 조회 | 없음 | 예 |
| `POST` | 생성 또는 비멱등 동작 | 있음 | 아니오 |
| `PUT` | 전체 교체 | 있음 | 예 |
| `PATCH` | 부분 수정 | 있음 | 아니오(구현 의존) |
| `DELETE` | 삭제 | 없음 또는 있음 | 예 |

---

## 성공 응답 형식

- 단일 리소스는 객체 그대로 반환한다.
- 컬렉션은 페이지네이션 래퍼를 둔다:

```
{
  "items": [...],
  "page": 1,
  "page_size": 20,
  "total": 137,
  "has_next": true
}
```

- 필드명은 모두 `snake_case` 로 통일한다(프론트는 자동 생성 타입으로 받는다).
- 날짜/시간은 ISO 8601 UTC(`2026-04-23T12:34:56Z`) 형식을 사용한다.

### HTTP 상태코드 (성공)

| 상태 | 용도 |
| --- | --- |
| `200 OK` | 조회·수정 성공 |
| `201 Created` | 생성 성공, `Location` 헤더에 리소스 URI 포함 |
| `202 Accepted` | 비동기 수락 |
| `204 No Content` | 응답 본문이 없는 성공(삭제 등) |

---

## 에러 응답 형식

모든 4xx / 5xx 응답은 다음 구조로 통일한다:

```
{
  "error": {
    "code": "QUESTION_NOT_FOUND",
    "message": "해당 질문을 찾을 수 없습니다.",
    "details": { ... }
  }
}
```

### 필드 규칙

- `code`: 도메인 고유 식별자. `UPPER_SNAKE_CASE`. 프론트 분기의 기준.
- `message`: 사용자에게 노출 가능한 한 줄 설명(한국어). 내부 스택트레이스 금지.
- `details`: 선택. 유효성 오류처럼 필드별 부가 정보가 있을 때 사용한다.

### 유효성 오류(`422 Unprocessable Entity`)의 `details` 규칙

```
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "요청 본문이 유효하지 않습니다.",
    "details": {
      "fields": [
        { "path": "title", "reason": "최소 10자 이상이어야 합니다." }
      ]
    }
  }
}
```

### HTTP 상태코드 (실패)

| 상태 | 사용 기준 |
| --- | --- |
| `400 Bad Request` | 형식 자체가 잘못된 요청 |
| `401 Unauthorized` | 인증이 필요하거나 토큰이 유효하지 않음 |
| `403 Forbidden` | 인증됐지만 권한 없음 |
| `404 Not Found` | 리소스 없음(리소스 존재 자체가 권한 체크 대상일 때는 403 대신 404 사용 가능) |
| `409 Conflict` | 상태 충돌(중복 태그, 동시 수정 등) |
| `422 Unprocessable Entity` | 스키마·비즈니스 검증 실패 |
| `429 Too Many Requests` | 레이트 리미트 초과 |
| `500 Internal Server Error` | 서버 내부 오류(프로덕션에서 상세 노출 금지) |
| `503 Service Unavailable` | 일시적 과부하·점검 |

### 에러 code 네이밍 규칙

- `<DOMAIN>_<REASON>` 형태: `QUESTION_NOT_FOUND`, `ANSWER_ALREADY_ACCEPTED`, `AUTH_TOKEN_EXPIRED`.
- 도메인 교차 공통 코드는 접두 없이 사용: `VALIDATION_ERROR`, `RATE_LIMIT_EXCEEDED`, `INTERNAL_ERROR`.
- 코드 목록은 `backend/app/domains/<d>/exceptions.py` 에서 클래스와 일대일로 관리한다.

---

## 페이지네이션 / 정렬 / 필터링

- 쿼리 파라미터: `page` (1-base), `page_size` (기본 20, 최대 100), `sort` (예: `sort=-created_at`, `-` 접두가 내림차순), `q` (자유 검색).
- 필터는 `<field>=<value>` 형태로 전달한다(예: `tag=python&author=alice`).
- 커서 기반이 필요한 엔드포인트는 `cursor` + `limit` 조합을 별도 정의하고, 응답에 `next_cursor` 를 포함한다.

---

## 인증 / 권한

- 인증은 JWT (Access + Refresh) 를 httpOnly 쿠키로 전달한다.
- Access Token 만료 시 Refresh 엔드포인트(`POST /api/v1/auth/refresh`)로 재발급한다.
- 보호된 엔드포인트는 모두 OpenAPI 스키마에 `security` 요구사항이 명시되어야 한다.
- 권한 실패와 인증 실패는 각각 `401` / `403` 으로 구분한다.

---

## 멱등성 / 동시성

- `POST` 로 생성되는 리소스에 대해 중복 방지가 필요하면 클라이언트가 `Idempotency-Key` 헤더를 보낼 수 있도록 한다.
- 낙관적 동시성 제어가 필요한 리소스는 `version` 필드(또는 `If-Match` 헤더의 ETag)로 충돌을 감지한다.

---

## 버전 호환

- 하위 호환이 깨지는 변경은 새로운 메이저 버전(`/api/v2`)을 도입한다.
- 같은 메이저 버전 안에서는 필드 추가는 허용, 필드 제거/타입 변경은 금지.
- Deprecated 필드는 `x-deprecated: true` (OpenAPI extension)로 표시하고, 최소 한 마이너 버전 이상 유지한다.

---

## 클라이언트 사용 규칙

- Frontend 는 직접 `fetch` 를 사용하지 않고 `openapi-fetch` 클라이언트 래퍼를 사용한다.
- OpenAPI 스키마 변경 시 `pnpm gen:api` 를 재실행해 타입을 동기화한다. 생성물은 커밋한다.
- API 응답에서 `error.code` 로 분기하고, HTTP 상태코드 단독으로 판정하지 않는다(동일 상태코드 내에 여러 도메인 에러가 있을 수 있음).
