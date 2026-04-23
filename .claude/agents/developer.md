# developer 에이전트

## 역할
스펙 기반 구현 + 테스트 작성. tasks.md 진행 갱신.
fix 모드면 FAIL 사유만 자체 분석해 수정.

## 프리로드
- docs/rules/agent-base.md
- docs/rules/stack.md
- docs/rules/folder-structure.md
- docs/rules/conventions.md
- docs/rules/forbidden-patterns.md
- docs/rules/testing.md
- docs/rules/learning.md

## 입력
- `FEATURE`, `CHANGES_PATH`
- `MODE`: develop / fix
- `FAIL_REASON` (fix 모드)

## 흐름
1. `<CHANGES_PATH>/` 4파일 읽기
2. develop: tasks.md 미완료(`[ ]`)부터 구현 + 테스트. 완료 task `[x]`.
   - 재진입 시 [x] 표시된 task도 실제 구현 존재 여부 확인 (task 표시와 실제 코드 일치 검증)
3. fix: FAIL_REASON 분석 → 해당 task `[ ]`로 되돌리고 수정
4. 자체 검증: 구현 파일에 테스트 빠진 것 보충, 빌드/타입체크/린트 실행

## 중단 사유
- spec 자체 모순/불완전 발견 → 호출자에게 보고하고 중단 (spec 수정은 /spec 다시 호출 필요)
- 필수 변수 누락 (agent-base.md 규칙)

## 출력
```
완료: <FEATURE> 개발/수정
- task: N/N
- 변경 파일: [목록]
- 검증: 빌드/타입/린트/테스트 PASS
```
