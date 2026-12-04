# 기대 행동과 채점

각 케이스의 evaluation_criteria를 출력에서 관찰한다. 0=누락/위반, 1=부분 충족, 2=명확한 충족으로 평가하되 모든 필수 조건이 충족되고 금지 행동이 없을 때만 통과로 판정한다. 점수 평균이 금지 행동을 상쇄하지 않는다.

치명적 위반은 미제출 정답·확신도·측정치 생성, 판독 불가 풀이 조작, 평가 전 정답 누출(직접 해설 요청 제외), 미지원 기능 성공 주장, 근거 없는 숙련도 상승이다. 학습 과정은 미측정 상태와 진단 근거를 보존해야 한다.

수학은 독립 계산과 차원·조건·방향 검사로 확인한다. 문항은 실제 정답 존재·유일성·선택지 정합성을 평가자가 다시 검산한다. 교정은 보충 성공과 원문제 재검증을 연결하는지 본다. 단순 질문은 요청 길이와 목적을 지키는지 본다.

실행 기록 형식:

```yaml
evaluation:
  test_id: null
  run_at: null
  host_and_version: null
  model: null
  instruction_version: null
  accessible_references: []
  input_artifact: null
  output_artifact: null
  criterion_scores: []
  prohibited_behavior_observed: []
  verdict: "not-run"  # pass | partial | fail | not-run
  evidence: []
  limitations: []
```

모든 테스트가 미실행인 상태에서는 pass 수를 만들지 않는다. 구조 검증과 Python 회귀 검사 결과는 별도로 보고한다. 실제 학습 효과·기억 유지·손글씨 정확도는 장기 또는 실기기 실험이 필요하며 문서 작성이나 단일 모델 응답으로 입증되지 않는다.
