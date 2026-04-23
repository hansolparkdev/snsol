# /sync 스킬

## 목적
QA 통과한 changes/<feature>를 current/에 반영하고 archive/로 이동.

---

## 사용법
```
/sync <feature>
```

---

## 사전 조건
- `docs/specs/changes/<feature>/.status` 가 `tested` 상태여야 함
- 아니면 "/dev로 QA 먼저 통과시키세요" 안내 후 중단
- 동일 plan의 이전 phase가 sync 안 됐으면(`<plan>-phase{N-1}`이 changes/에 남아있으면) 경고 후 진행 여부 확인

---

## 스텝

### 1. Sync (changes/specs → current/specs)

`docs/specs/changes/<feature>/specs/<capability>/spec.md` 의 마킹별로 처리:

- **ADDED**: `docs/specs/current/<capability>/spec.md` 생성 또는 `## ADDED Requirements` 블록 병합
- **MODIFIED**: 해당 `### Requirement: <이름>` 블록 덮어쓰기
- **REMOVED**: 해당 `### Requirement: <이름>` 블록 삭제

처리 순서: REMOVED → MODIFIED → ADDED (충돌 방지)

다중 capability 영향 시 capability별 순차 처리.

### 2. Archive

```
docs/specs/changes/<feature>/   →   docs/specs/archive/YYYY-MM-DD-<feature>/
```

원본 폴더 이동 (.status 포함).

### 3. 보고
```
✅ 동기화 완료
- current 반영: <c1>(ADDED), <c2>(MODIFIED), ...
- 아카이브: docs/specs/archive/YYYY-MM-DD-<feature>/
```

---

## 규칙
- 충돌(같은 Requirement에 다른 변경) 발견 시 중단 + 사용자 보고.
- 커밋은 사용자 명시 승인 시에만.
