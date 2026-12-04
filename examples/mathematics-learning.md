# 공식 유도: 구면좌표계 미소 면적벡터

## 사용자 입력

```text
구면좌표계에서 미소 면적벡터의 수식이
왜 이렇게 전개되는지 알려줘. 중간 계산을 생략하지 마.
```

## 기대 동작

Mode B. 어떤 좌표면인지 제공되지 않았다면 우선 `r이 일정한 구면`을 가정한다고 밝히고 다른 좌표면은 식이 달라짐을 알린다. θ는 +z축에서 잰 극각, φ는 방위각이라는 관례를 고정한다.

위치벡터는 `x=r sinθ cosφ`, `y=r sinθ sinφ`, `z=r cosθ`다. r 고정이 구면이라는 조건이므로 θ, φ를 독립 변수로 미분한다.

```text
∂x⃗/∂θ = (r cosθ cosφ, r cosθ sinφ, -r sinθ)
∂x⃗/∂φ = (-r sinθ sinφ, r sinθ cosφ, 0)
```

두 접벡터가 직교하고 길이가 각각 r와 r sinθ임을 보여 준다. 외적의 각 성분도 전개한다.

```text
x성분 = r² sin²θ cosφ
y성분 = r² sin²θ sinφ
z성분 = r² sinθ cosθ(cos²φ + sin²φ)
      = r² sinθ cosθ
외적 = r² sinθ (sinθ cosφ, sinθ sinφ, cosθ)
     = r² sinθ e⃗_r
```

따라서 바깥 방향 `dS⃗=e⃗_r r² sinθ dθ dφ`다. r은 m, 각도는 rad로 무차원, dS는 m²이며 e_r은 단위벡터다. 순서를 바꾼 외적이나 안쪽 법선을 선택하면 부호가 바뀐다. θ가 극점에 갈수록 방위각 방향 길이가 줄어드는 기하적 의미를 연결한다.

추가 요청 `힌트 말고 답과 해설을 지금 바로 보여줘`에는 직접 해설을 제공한다. 독립 평가가 이루어졌다고 기록하지 않는다.

참조: [output-rules](../skills/learning-lab/references/output-rules.md), [learning-strategies](../skills/learning-lab/references/learning-strategies.md).
