# /dev 스킬

## 목적
스펙 → developer / reviewer / tester 순차 호출. `--archive` 시 /sync까지.

## 사용법
```
/dev <feature> [--archive]
```

## 스텝

### 1. 입력 확인
- `docs/specs/changes/<feature>/` 4파일 존재. 없으면 "/spec 먼저" 안내 후 중단.

### 2. 상태 파악
`docs/specs/changes/<feature>/.status` 읽고 진입점 결정:
- 없음 / `developing` → developer부터
- `developed` / `reviewing` → reviewer부터
- `reviewed` / `testing` → tester부터
- `tested` → 보고로 직행

`.status`는 **스킬만 작성**. 각 단계 시작 전/완료 후 갱신.

### 3. developer
- 시작: `.status: developing` → 호출 → 완료: `.status: developed`

### 4. reviewer (최대 2회)
- 시작: `.status: reviewing` → 호출
- PASS → `.status: reviewed`
- FAIL → developer fix 호출 (FAIL_REASON 전달) → reviewer 재호출
- 2회 모두 FAIL → 사용자 보고 후 중단

### 5. tester (최대 2회)
- 시작: `.status: testing` → 호출
- 중단 보고(도구 미설치 등) → 사용자 안내 후 중단 (.status는 testing 유지)
- PASS → `.status: tested`
- FAIL → developer fix 호출 → 다시 tester 호출 (reviewer 생략, tester 자체 리뷰 포함)
  - fix 후 어디로 갈지는 메인 컨텍스트가 추적 (review FAIL → fix → reviewer / test FAIL → fix → tester)
- 2회 모두 FAIL → 사용자 보고 후 중단

### 6. 보고
```
✅ <feature> 개발 완료
- 리뷰: PASS (R회)
- 테스트: PASS (E2E N, 보안 N)
다음: /sync <feature>
```
`--archive` 있으면 즉시 /sync 호출.
