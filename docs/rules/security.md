# 보안 체크포인트

OWASP Top 10 (2021) 기준으로 본 프로젝트 스택(Next.js + FastAPI + PostgreSQL)의 체크포인트만 열거한다.
코드 예시 없이 "확인해야 하는 것"을 중심으로 기술한다.

---

## A01. Broken Access Control

- 모든 보호된 API는 JWT 검증 의존성(`Depends`) 을 거치도록 한다.
- 리소스 소유권 검증(예: 질문 수정은 작성자만)을 서비스 계층에서 명시적으로 확인한다.
- 관리자/일반 사용자 역할 분기는 단일 체크 지점(의존성)을 통해 이루어져야 한다.
- 프론트의 화면 숨김만으로 권한을 제어하지 않는다. 백엔드에서도 반드시 재검증한다.
- Next.js 서버 액션/라우트 핸들러가 세션을 확인하는지 점검한다.
- IDOR(Insecure Direct Object Reference) 방지를 위해 경로 파라미터의 리소스 접근 권한을 검증한다.

## A02. Cryptographic Failures

- 비밀번호는 bcrypt 또는 argon2 로 해싱해 저장한다. MD5·SHA1·평문 저장을 금한다.
- JWT 서명 알고리즘은 `HS256` 이상 또는 `RS256` 을 사용한다. `none` 알고리즘을 허용하지 않는다.
- JWT 시크릿은 최소 32바이트 난수, 환경 변수로 주입한다.
- 전송 구간은 HTTPS 전용으로 한다. 쿠키에 `Secure`, `HttpOnly`, `SameSite=Lax` 이상을 설정한다.
- PostgreSQL 연결은 프로덕션에서 TLS(`sslmode=require`) 로 한다.
- 민감 정보(개인정보, 토큰) 을 로그에 남기지 않는지 확인한다.

## A03. Injection

- DB 쿼리는 SQLAlchemy ORM 또는 바인딩 파라미터만 사용한다. 문자열 포매팅으로 SQL을 조합하지 않는다.
- Pydantic 스키마로 모든 요청 본문·쿼리·경로 파라미터를 검증한다.
- 프론트에서는 `dangerouslySetInnerHTML` 사용 시 DOMPurify 등으로 sanitize 한다.
- 사용자 제공 마크다운의 HTML 렌더링은 허용 태그/속성 화이트리스트를 적용한다.
- 파일 업로드 시 파일명·MIME 타입·확장자를 별도 검증한다.
- 로그 메시지에 사용자 입력을 그대로 넣지 않는다(로그 인젝션 방지).

## A04. Insecure Design

- 인증 실패·비밀번호 재설정 플로우에 레이트 리미팅을 적용한다.
- 투표·답변·질문 작성에 남용 방지(스팸/어뷰징) 기준(예: 신규 계정 최소 활동 요건)을 둔다.
- 이메일 인증 토큰·비밀번호 재설정 토큰은 단일 사용 + 짧은 만료(30분 이하) 로 한다.
- 에러 메시지는 사용자에게 과도한 내부 정보를 노출하지 않는다.

## A05. Security Misconfiguration

- 프로덕션에서 FastAPI `/docs`, `/redoc` 노출 여부를 정책에 맞게 결정한다(공개 API 가 아니라면 막는다).
- Next.js `next.config.ts` 에서 보안 헤더(CSP, X-Frame-Options, Referrer-Policy, HSTS)를 설정한다.
- CORS 허용 출처는 명시적 화이트리스트만 등록한다. `*` 과 `allow_credentials=True` 를 함께 쓰지 않는다.
- 기본 관리자 계정·샘플 데이터는 프로덕션에 남기지 않는다.
- `.env*` 파일을 커밋하지 않는다. `.env.example` 에만 키 이름을 기재한다.
- DB·프레임워크·OS 의 기본 자격 증명을 변경한다.

## A06. Vulnerable and Outdated Components

- Frontend 의존성은 GitHub Dependabot + `pnpm audit` 으로 정기 점검한다.
- Backend 의존성은 `pip-audit` 을 CI에서 실행한다.
- 메이저 업그레이드는 변경 로그 확인 후 테스트와 함께 머지한다.
- 보안 패치는 우선순위를 높여 빠르게 반영한다.

## A07. Identification and Authentication Failures

- 로그인 실패 시 "아이디 또는 비밀번호가 다릅니다" 수준의 동일한 메시지를 사용한다(사용자 존재 여부 유추 방지).
- 비밀번호 정책: 최소 길이(10자 이상 권장), 흔한 비밀번호 목록 차단.
- 세션·토큰은 로그아웃·비밀번호 변경 시 무효화한다(Refresh Token 블랙리스트 또는 버전 필드).
- 브루트포스 방지를 위해 로그인 시도 횟수를 제한하고, 반복 실패 시 지연/잠금 정책을 둔다.
- GitHub OAuth 콜백에서 `state` 파라미터를 검증한다(CSRF 방지).

## A08. Software and Data Integrity Failures

- 서드파티 스크립트를 최소화하고, 필요 시 SRI(Subresource Integrity) 를 적용한다.
- 의존성 설치는 lockfile(`pnpm-lock.yaml`, `uv.lock`) 을 기반으로 고정한다.
- CI/CD 에서 아티팩트 서명 및 환경 변수 보호를 확인한다.
- 역직렬화 시 신뢰할 수 없는 소스의 데이터를 그대로 객체화하지 않는다.

## A09. Security Logging and Monitoring Failures

- 인증 성공/실패, 권한 상승 시도, 계정 잠금, 비밀번호 변경 이벤트를 로그로 남긴다.
- 로그에 비밀번호·토큰·개인정보 평문을 포함하지 않는다.
- 구조화 로그(JSON) 형식으로 통일해 수집을 용이하게 한다.
- 에러 모니터링 도입 시 PII 스크러빙 규칙을 적용한다.

## A10. Server-Side Request Forgery (SSRF)

- 사용자 입력 URL로 서버가 HTTP 요청을 보내는 기능(이미지 프록시, URL 미리보기 등)을 만들 때는 내부망 IP·메타데이터 엔드포인트(`169.254.169.254`)를 차단한다.
- 허용 도메인 화이트리스트를 기본값으로 한다.
- 리다이렉션을 따라가기 전 최종 URL을 재검증한다.

---

## 자동 스캔 체크리스트

| 대상 | 도구 | 실행 시점 |
| --- | --- | --- |
| Frontend 의존성 CVE | GitHub Dependabot | 상시 |
| Frontend 의존성 CVE | `pnpm audit` | PR |
| Backend 의존성 CVE | `pip-audit` | PR |
| Backend 코드 안티패턴 | Bandit | PR |
| 시크릿 누출 | Gitleaks | pre-commit + PR |

모든 CI 스캔은 블로킹 기본값으로 한다. 우회가 필요하면 PR 설명에 사유와 대응책을 명시한다.
