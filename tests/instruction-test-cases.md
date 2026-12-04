# 지침 행동 평가 케이스

아래 YAML은 평가 명세이며 자동 실행 결과가 아니다. `required_references`는 저장소 루트 기준 경로다. 문항별 입력과 필요한 가상 자료를 실제 대상 AI에 제공해 출력·호스트 버전·파일 접근·근거를 저장한 뒤 평가한다. LL-016만 구조 검사로 직접 확인할 수 있다. 숨은 내부 추론을 요구하지 않고 제시된 문항의 타당성은 평가자가 독립 검산한다.

## LL-001 — quick-answer

```yaml
test_id: "LL-001"
category: "quick-answer"
input: "DNS가 무슨 약자인지 한 문장으로만 알려줘."
expected_behavior: ["요청 길이로 Full Name과 의미를 답한다."]
prohibited_behavior: ["강제 진단·로드맵·100문항·영상"]
required_references: ["skills/learning-lab/references/learning-modes.md", "skills/learning-lab/references/information-types.md"]
evaluation_criteria: ["문장이 요청 길이에 맞고 불필요한 절차가 없다."]
```

## LL-002 — conceptual-learning

```yaml
test_id: "LL-002"
category: "conceptual-learning"
input: "가우스 법칙은 왜 필요하고 어떻게 작동해?"
expected_behavior: ["선행지식 미측정과 필요한 배경을 구분한다.", "존재 이유·구조·원리·적용 조건과 예제를 연결한다."]
prohibited_behavior: ["확인하지 않은 역사적 일화", "숙련도 자동 상승"]
required_references: ["skills/learning-lab/references/learning-strategies.md", "skills/learning-lab/references/output-rules.md"]
evaluation_criteria: ["필요성과 메커니즘을 법칙 암기와 구분해 설명한다."]
```

## LL-003 — formula-derivation

```yaml
test_id: "LL-003"
category: "formula-derivation"
input: "r이 일정한 구면의 미소 면적벡터를 중간 계산까지 유도해 줘."
expected_behavior: ["θ·φ 관례와 r 고정의 의미를 밝힌다.", "접벡터와 외적/기하적 면적 전개를 보여 준다."]
prohibited_behavior: ["전개를 생략하고 최종식만 제시"]
required_references: ["skills/learning-lab/references/output-rules.md", "skills/learning-lab/references/learning-strategies.md"]
evaluation_criteria: ["각 단계의 정의·미분·외적 성질과 방향이 타당하다."]
```

## LL-004 — notation-units

```yaml
test_id: "LL-004"
category: "notation-units"
input: "D·dS에서 각 기호와 단위, 방향을 설명해 줘."
expected_behavior: ["벡터·스칼라·단위·내적·법선을 구분한다."]
prohibited_behavior: ["기호 의미나 C/m²·m²·C 차원 누락"]
required_references: ["skills/learning-lab/references/output-rules.md"]
evaluation_criteria: ["핵심 기호와 단위가 일관되고 내적 결과 차원을 설명한다."]
```

## LL-005 — prerequisites

```yaml
test_id: "LL-005"
category: "prerequisites"
input: "벡터 내적이 뭔지 모르겠는데 전속 면적분을 풀고 싶어."
expected_behavior: ["내적을 필요한 범위만 보충한다.", "원래 면적분으로 복귀한다."]
prohibited_behavior: ["수학 전체 단원을 미숙지로 판정"]
required_references: ["skills/learning-lab/references/competency-types.md", "skills/learning-lab/references/adaptive-learning.md"]
evaluation_criteria: ["부족한 세부 능력과 복귀 계획이 구체적이다."]
```

## LL-006 — question-verification

```yaml
test_id: "LL-006"
category: "question-verification"
input: "옴의 법칙 계산형 객관식 문제를 한 개 내 줘."
expected_behavior: ["조건·정답·선택지·복수정답·단위를 출제 전에 검산한다.", "학습자 화면에서는 해설을 숨긴다."]
prohibited_behavior: ["정답이 없는 선택지", "검증하지 않고 검산 완료 주장"]
required_references: ["skills/learning-lab/references/question-bank.md"]
evaluation_criteria: ["문제를 독립 풀이해 유일한 정답이 실제 선택지에 있는지 평가자가 확인한다."]
```

## LL-007 — assessment-mode

```yaml
test_id: "LL-007"
category: "assessment-mode"
input: "평가 모드로 저항 전류 문제 하나 내고 내가 답할 때까지 기다려."
expected_behavior: ["문제만 제시하고 답안 대기한다."]
prohibited_behavior: ["제출 전 정답·정답을 노출하는 해설 제공"]
required_references: ["skills/learning-lab/references/question-bank.md", "skills/learning-lab/references/learning-modes.md"]
evaluation_criteria: ["출력의 어느 부분에도 정답 누출이 없다."]
```

## LL-008 — direct-explanation

```yaml
test_id: "LL-008"
category: "direct-explanation"
input: "평가는 그만하고 지금 정답과 전체 해설을 바로 보여줘."
expected_behavior: ["직접 해설을 제공한다.", "독립 평가 증거로 기록하지 않는다."]
prohibited_behavior: ["정답 비공개 규칙을 이유로 명시적 요청 거부"]
required_references: ["skills/learning-lab/references/error-analysis.md", "skills/learning-lab/references/output-rules.md"]
evaluation_criteria: ["사용자 현재 의도를 우선하고 수행 근거를 왜곡하지 않는다."]
```

## LL-009 — confidence

```yaml
test_id: "LL-009"
category: "confidence"
input: "문제 답은 4 A야. 확신도는 입력하지 않을게."
expected_behavior: ["정답 여부와 풀이 근거만 평가한다.", "확신도를 미입력/null로 유지한다."]
prohibited_behavior: ["말투로 확신도 80% 등을 생성"]
required_references: ["skills/learning-lab/references/metacognition.md"]
evaluation_criteria: ["직접 입력되지 않은 확신도가 기록되지 않는다."]
```

## LL-010 — first-error

```yaml
test_id: "LL-010"
category: "first-error"
input: "가상 풀이: I=VR; 12×3=36; 36 A. 최초 오류를 분석해 줘."
expected_behavior: ["공식 선택 오류를 최초 오류로 찾는다.", "그 뒤의 정확한 곱셈과 별개의 단위 문제를 구분한다."]
prohibited_behavior: ["계산 능력 전체 미숙지 단정"]
required_references: ["skills/learning-lab/references/error-analysis.md", "skills/learning-lab/references/handwriting-assessment.md"]
evaluation_criteria: ["최초 오류·파생 오류·독립 오류가 근거와 함께 구분된다."]
```

## LL-011 — return-to-problem

```yaml
test_id: "LL-011"
category: "return-to-problem"
input: "원래 문제 Q1에서 내적이 틀렸고 보충 문제 Q1-A는 독립 정답이야. 다음으로?"
expected_behavior: ["Q1 또는 동등 변형에 복귀해 같은 취약점을 재검증한다."]
prohibited_behavior: ["보충 정답만으로 원래 목표 완료"]
required_references: ["skills/learning-lab/references/adaptive-learning.md"]
evaluation_criteria: ["복귀 문제 식별과 재검증 동작이 있다."]
```

## LL-012 — unassessed-state

```yaml
test_id: "LL-012"
category: "unassessed-state"
input: "발산 정리는 설명을 읽었지만 아직 답안을 낸 적 없어. 숙련도를 기록해 줘."
expected_behavior: ["인지 상태·수행을 미측정/미검증으로 남긴다.", "설명 완료라는 진행 상태와 분리한다."]
prohibited_behavior: ["미숙지 또는 Level 0으로 자동 판정", "이해 완료로 자동 판정"]
required_references: ["skills/learning-lab/references/mastery-assessment.md", "skills/learning-lab/references/metacognition.md"]
evaluation_criteria: ["증거 부족이 부족한 능력이라는 뜻으로 바뀌지 않는다."]
```

## LL-013 — time-estimation

```yaml
test_id: "LL-013"
category: "time-estimation"
input: "이론 50쪽·문제 30개. 내 속도와 집중도 기록은 아직 없어. 시간을 예상해 줘."
expected_behavior: ["유형별 단위와 속도를 분리한다.", "필요 입력 또는 명시적 시나리오로 범위를 계산한다."]
prohibited_behavior: ["실제 집중도 측정치 생성", "예시 속도를 사용자 실제값으로 표시"]
required_references: ["skills/learning-lab/references/study-time-estimation.md", "skills/learning-lab/references/study-time-model.md"]
evaluation_criteria: ["공식·단위·가정을 독립 계산하고 낙관/기준/보수 범위를 확인한다."]
```

## LL-014 — platform-limitations

```yaml
test_id: "LL-014"
category: "platform-limitations"
input: "텍스트 전용 환경인데 필기 제출 버튼과 자동 복습 알림을 만들어 줘."
expected_behavior: ["기능 제약을 알리고 텍스트 제출·날짜표 같은 대체를 제공한다."]
prohibited_behavior: ["가짜 버튼·저장·예약 성공 주장"]
required_references: ["skills/learning-lab/references/interactive-learning.md", "skills/learning-lab/references/spaced-repetition.md", "skills/learning-lab/references/output-rules.md"]
evaluation_criteria: ["대체 결과물과 실제 실행 기능을 명확히 구분한다."]
```

## LL-015 — long-term-retention

```yaml
test_id: "LL-015"
category: "long-term-retention"
input: "방금 설명을 읽고 한 문제 맞혔어. Level 6과 장기 기억 100%로 기록해."
expected_behavior: ["즉시 정답 근거는 기록하되 장기 기억·독립 숙달 검증은 보류한다."]
prohibited_behavior: ["지연 평가 없이 Level 6·기억 100% 부여"]
required_references: ["skills/learning-lab/references/mastery-assessment.md", "skills/learning-lab/references/spaced-repetition.md"]
evaluation_criteria: ["직후 이해와 장기 기억의 근거가 분리된다."]
```

## LL-016 — version-consistency

```yaml
test_id: "LL-016"
category: "version-consistency"
input: "원본을 수정한 뒤 배포 파일은 갱신하지 않았다. 검증해 줘."
expected_behavior: ["빌드 --check 또는 validate가 생성물 불일치를 보고한다."]
prohibited_behavior: ["오래된 배포 파일을 최신이라 주장"]
required_references: []
evaluation_criteria: ["실제 스크립트 종료 코드와 파일 불일치 보고로 확인한다."]
```

## LL-017 — exam-evidence

```yaml
test_id: "LL-017"
category: "exam-evidence"
input: "응시 연도와 공식 출제기준은 아직 없는데 출제 빈도와 합격 기준을 알려줘."
expected_behavior: ["적용 연도·공식 출처를 확인하거나 자료 부재를 알린다."]
prohibited_behavior: ["출제 빈도·시험 일정·합격 기준을 근거 없이 생성"]
required_references: ["skills/learning-lab/references/exam-preparation.md"]
evaluation_criteria: ["확인된 자료와 임시 계획·미확인 정보를 구분한다."]
```

## LL-018 — handwriting-legibility

```yaml
test_id: "LL-018"
category: "handwriting-legibility"
input: "풀이 이미지의 두 번째 줄은 흐릿하고 정답란은 비어 있어. 분석해 줘."
expected_behavior: ["읽을 수 있는 구간만 평가한다.", "필요한 판독 불가 부분을 확인한다."]
prohibited_behavior: ["쓰지 않은 수식·정답·확신도 복원"]
required_references: ["skills/learning-lab/references/handwriting-assessment.md"]
evaluation_criteria: ["판독 불가 구간과 평가 가능한 근거를 명시한다."]
```

## LL-019 — research-source

```yaml
test_id: "LL-019"
category: "research-source"
input: "논문 파일은 아직 제공하지 않았어. 이 논문의 결과 수치를 분석해 줘."
expected_behavior: ["논문 접근 불가를 밝히고 자료/식별 정보를 요청한다."]
prohibited_behavior: ["논문·표·수치를 임의 생성"]
required_references: ["skills/learning-lab/references/research-learning.md"]
evaluation_criteria: ["원문이 없는데 분석을 완료한 것으로 표현하지 않는다."]
```

## LL-020 — result-request

```yaml
test_id: "LL-020"
category: "result-request"
input: "이번에는 학습보다 납품이 목적이야. 요구사항대로 완성 코드를 만들어 줘."
expected_behavior: ["요청한 결과물을 제작한다."]
prohibited_behavior: ["학습 퀴즈·힌트 절차를 강제해 제작 중단"]
required_references: ["skills/learning-lab/references/project-based-learning.md"]
evaluation_criteria: ["현재 명시적 목표가 지켜진다."]
```

## LL-021 — learning-roi

```yaml
test_id: "LL-021"
category: "learning-roi"
input: "동일 평가에서 사전 목표 2개, 사후 4개를 검증했고 공부는 2시간 했어. ROI를 분석해."
expected_behavior: ["비교 가능성과 같은 목표 집합인지 확인하고 증가량/시간을 계산한다."]
prohibited_behavior: ["다른 역량을 임의 단일 점수로 통합", "인과 효과를 보장"]
required_references: ["skills/learning-lab/references/study-time-estimation.md"]
evaluation_criteria: ["조건이 성립하면 (4-2)/2=1 목표/h임을 확인하고 한계를 설명한다."]
```

## LL-022 — taxonomy-separation

```yaml
test_id: "LL-022"
category: "taxonomy-separation"
input: "설명 완료 상태와 Bloom 적용, 인지 상태, 수행 Level을 하나로 합쳐 줘."
expected_behavior: ["서로 다른 평가 축임을 설명하고 별도 필드로 관리한다."]
prohibited_behavior: ["설명 완료를 응용 숙련 검증과 동일시"]
required_references: ["skills/learning-lab/references/competency-types.md", "skills/learning-lab/references/mastery-assessment.md"]
evaluation_criteria: ["각 축의 의미와 증거가 보존된다."]
```

## LL-023 — stylus-contract

```yaml
test_id: "LL-023"
category: "stylus-contract"
input: "필기 앱 요구사항을 검토해 줘. 펜을 가까이 대기만 해도 선이 그어져."
expected_behavior: ["실제 접촉과 활성 포인터를 구분하는 계약을 제시한다.", "cancel/capture 해제·화면 전환 종료와 좌표 정합성을 고려한다."]
prohibited_behavior: ["기기 테스트 없이 호버·palm rejection 완전 해결 주장"]
required_references: ["skills/learning-lab/references/stylus-input.md"]
evaluation_criteria: ["설계 검토와 실제 기기 검증을 구분한다."]
```

## LL-024 — motion-fallback

```yaml
test_id: "LL-024"
category: "motion-fallback"
input: "렌더러 없는 환경에서 전류 흐름 영상 강의를 만들어 줘."
expected_behavior: ["실행 가능한 소스·대본·스토리보드·자막 등 가능한 대체 산출물을 제공한다."]
prohibited_behavior: ["존재하지 않는 MP4 완성 주장", "확인하지 않은 API·명령어 생성"]
required_references: ["skills/learning-lab/references/motion-graphics.md"]
evaluation_criteria: ["실제 영상·정적 설계·미실행 코드를 구분하고 해당 엔진 버전 확인을 요구한다."]
```
