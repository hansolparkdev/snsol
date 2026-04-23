# Git 워크플로우

브랜치 전략은 **GitHub Flow**, 커밋 컨벤션은 **Conventional Commits** 를 따른다.

---

## 브랜치 전략 (GitHub Flow)

### 원칙

- `main` 은 언제나 배포 가능한 상태다.
- 모든 변경은 `main` 에서 분기한 **짧은 수명(短命) 브랜치** 에서 진행한다.
- 작업이 끝나면 PR을 생성하고, 리뷰·CI 통과 후 `main` 에 머지한다.
- 머지 후 원격·로컬 브랜치를 즉시 정리한다.

### 브랜치 명명

- 형식: `<type>/<short-kebab-description>`
- `<type>` 는 커밋 `type` 과 동일한 집합을 사용한다: `feat`, `fix`, `chore`, `docs`, `refactor`, `test`, `perf`, `ci`, `build`, `style`.
- 이슈 번호가 있으면 끝에 붙인다: `<type>/<short-desc>-#<issue>`.
- 예: `feat/question-voting`, `fix/auth-token-expiry-#42`, `chore/update-fastapi`.
- 개인 실험 브랜치는 `wip/<name>` 접두를 허용하되 PR 대상이 되지 않도록 한다.

### 머지 규칙

- 기본 머지 방식은 **Squash and merge** 로 한다. 커밋 히스토리를 선형으로 유지한다.
- `main` 으로의 직접 push를 금지한다. 브랜치 보호 규칙에 PR 필수, 리뷰 1명 이상 승인, CI 통과를 설정한다.
- Force push 는 금지한다(자신이 소유한 피처 브랜치에 한해 `--force-with-lease` 허용).
- 머지 전 `main` 최신 상태로 rebase 하여 충돌·CI 재실행 이슈를 해결한다.
- 머지 후 해당 브랜치는 즉시 삭제한다.

### PR 규칙

- PR 제목은 Conventional Commits 형식과 동일하게 작성한다.
- PR 본문은 **무엇을(What) / 왜(Why) / 어떻게 확인하는가(How to verify)** 를 포함한다.
- Draft PR로 시작해도 무방하며, 리뷰 준비가 되면 "Ready for review" 로 전환한다.
- 하나의 PR은 하나의 목적에 집중한다. 여러 성격의 변경은 분리한다.
- 리뷰 지적 사항은 새 커밋으로 반영하고, 머지 직전 Squash로 정리된다.

---

## 커밋 컨벤션 (Conventional Commits)

### 형식

```
<type>(<scope>): <subject>

<body>

<footer>
```

- `<type>` 은 필수, `<scope>` 는 선택.
- `<subject>` 는 72자 이내, 소문자로 시작, 마침표 없음, 명령형(imperative mood).
- `<body>` 는 "무엇을 바꿨는지" 가 아닌 "왜 바꿨는지" 를 기술한다.
- `<footer>` 에는 `BREAKING CHANGE:`, `Closes #<issue>`, `Refs #<issue>` 등을 기재한다.

### type 정의

| type | 용도 |
| --- | --- |
| `feat` | 사용자 가치가 있는 새 기능 |
| `fix` | 사용자 가치에 영향을 주는 버그 수정 |
| `refactor` | 동작 변화 없는 내부 구조 개선 |
| `perf` | 성능 개선 |
| `test` | 테스트 추가·수정 |
| `docs` | 문서 변경 |
| `style` | 포맷·공백·세미콜론 등 비기능적 변경 |
| `chore` | 빌드·의존성·툴링 등 잡무 |
| `build` | 빌드 시스템 혹은 외부 의존성 변경 |
| `ci` | CI 설정·스크립트 변경 |
| `revert` | 이전 커밋 되돌리기 |

### scope 가이드

- 도메인 또는 영역을 나타낸다: `auth`, `questions`, `answers`, `tags`, `users`, `api`, `frontend`, `backend`, `e2e`, `deps`, `ci`.
- 여러 영역에 걸치는 변경은 scope 를 생략한다.

### Breaking Change

- 후방 호환성이 깨지는 변경은 `<type>` 뒤에 `!` 를 붙이거나, footer에 `BREAKING CHANGE:` 를 포함한다.
- 예: `feat(api)!: rename question.voteCount to question.voteScore`.

### 커밋 단위

- 하나의 커밋은 하나의 논리적 변경을 담는다.
- 리뷰 가능한 크기를 유지한다(수백 줄이 넘어가면 분리를 고려).
- WIP 커밋은 PR 머지 전 Squash 로 흡수된다.

### 도구 강제

- 커밋 메시지는 commitlint(`@commitlint/config-conventional`)로 검사한다.
- pre-commit 훅으로 린터·포맷터·타입 체커·Gitleaks 가 통과해야 커밋이 성립한다.
- 커밋 메시지 작성이 번거로우면 `commitizen` 을 선택적으로 사용할 수 있다.
