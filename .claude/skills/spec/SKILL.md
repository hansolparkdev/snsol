# /spec 스킬

## 목적
사용자 입력을 architect에 전달 → 산출물 검증.

---

## 사용법
```
/spec <plan명>           ← plan.md 있는 경우
/spec <요구사항 텍스트>   ← plan.md 없는 경우
```

---

## 스텝

### 1. 입력 파악
- `docs/plans/<arguments>/plan.md` 존재 → PLAN_BASED
- 미존재 → REQUIREMENT_BASED

### 2. 사용자에게 묻기
- UI가 있는 프로젝트(웹/모바일/데스크톱/게임 — stack.md 확인)면 디자인 시안 경로/링크. 없으면 패스.
- REQUIREMENT_BASED이면 메인 Claude가 요구사항에서 kebab-case feature명을 추출해 제안 후 확인

### 3. architect 호출
변수 정의는 architect.md 참조. 메인 Claude 대화 맥락은 `CONVERSATION_CONTEXT`로 전달.

### 4. 검증
- `<CHANGES_PATH>/<feature>/` 하위에 proposal/design/tasks/spec 파일 존재
- 각 파일의 핵심 필드 (포맷은 architect.md 참조)

### 5. 보고
```
✅ 스펙 완료
feature: <feature명> (영향: <c1> ADDED, <c2> MODIFIED)
다음: /dev <feature명>
```
