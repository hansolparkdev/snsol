# /planning 스킬

## 목적
인터뷰 → planner/critic 호출 → 검증된 plan.md 저장.

---

## 스텝

### 1. 사용자 인터뷰
부족한 정보만 묻는다:
- 무엇을 / 왜 / 누가 / 성공 조건 / 기존 기능과의 관계
- 놓친 것 추천 (관련 기능, 예외 케이스)
- 기능명 확정

기존 plan.md 있으면 덮어쓸지 확인.

### 2. planner (draft)
전달: `INTERVIEW_CONTENT`, `OUTPUT_PATH`, `MODE: draft`

### 3. critic
전달: `PLAN_CONTENT`
- PASS → Step 5
- FAIL → Step 4

### 4. planner (revise)
전달: `EXISTING_PLAN`, `CRITIC_FEEDBACK`, `MODE: revise`
→ Step 3 재실행. **critic 호출 최대 2회**, 초과 시 사용자 판단 요청.

### 5. planner (split-phases)
전달: `EXISTING_PLAN`, `MODE: split-phases`
완료 후 `## 페이즈` 섹션 추가 확인.

### 6. 검증
- OUTPUT_PATH 파일 존재
- planner.md 포맷의 필수 섹션 존재
- 페이즈 1개 이상

### 7. 보고
```
✅ 기획서 완료
저장: docs/plans/<기능명>/plan.md
페이즈: N개
다음: /spec <기능명>
```
