# Learning Lab

**AI Personal Learning OS** · 버전: [VERSION](VERSION) · [English](README.en.md) · [MIT License](LICENSE)

> Learning Lab은 AI를 개인 맞춤형 학습 지도사이자 메타인지 기반 개인 학습 운영체제로 활용하기 위한 오픈소스 학습 프레임워크입니다.

ChatGPT 프로젝트에 파일 하나를 올리고 실행 지침을 붙여 넣으면 시작할 수 있습니다. Codex·Claude Code에서는 Agent Skill로 설치할 수 있습니다. 이 저장소는 학습 지침과 재사용 자료를 제공하며, 독립 실행 학습 앱은 포함하지 않습니다.

**바로 시작:** [ChatGPT 설치](platforms/chatgpt/README.md) · [핵심 파일](dist/chatgpt/learning-lab-core.md) · [프로젝트 지침](dist/chatgpt/PROJECT_INSTRUCTIONS.md) · [ChatGPT ZIP](dist/learning-lab-chatgpt.zip) · [Skill ZIP](dist/learning-lab-skill.zip)

## 1. Learning Lab 소개

설명 소비에서 끝나지 않고 학습자가 스스로 설명하고, 문제를 풀고, 새로운 상황에 적용하는 것을 목표로 합니다. 개념·시험·실습·연구 등 목적에 맞춰 도움을 조절하고, 검증된 성취를 학습 기록으로 남기도록 안내합니다.

## 2. 프로젝트 개발 배경

제공된 학습 실험실 3.1 통합지침을 여러 AI 환경에서 재사용하기 위해 시작했습니다. 기존 철학과 상세 규칙을 유지하면서 필요한 지침을 찾기 쉬운 모듈과 일반 사용자용 배포 파일로 구성했습니다. 개인 이력이나 실제 학습 기록은 포함하지 않습니다.

## 3. 해결하고자 하는 문제

- 설명을 이해한 느낌을 실제 독립 수행 능력으로 착각하는 문제
- 같은 내용을 반복하면서 취약점과 최초 오류를 놓치는 문제
- 진도·정답률·숙련도·장기 기억을 하나의 점수로 혼동하는 문제
- AI 환경을 바꿀 때 지침이 흩어지거나 버전이 달라지는 문제
- 지원하지 않는 저장·필기·영상 기능을 완성된 것처럼 표현하는 문제

## 4. 핵심 학습 철학

학습의 7가지 목적은 **인식·이해·예측·수행·분별·창조·성찰**입니다. AI는 자료 구조화와 설명·피드백을 돕고, 인간은 사고·인출·실습·판단·창조를 직접 수행합니다. AI가 푼 문제를 학습자가 푼 것으로 기록하지 않습니다.

9가지 역량과 20가지 정보 유형으로 전략을 고르고, Bloom의 학습 깊이와 검증된 수행 숙련도를 별도로 관리합니다. 이 분류는 프로젝트의 실용적 체계이며 유일한 학술 표준으로 주장하지 않습니다.

## 5. 주요 기능

| 영역 | 지침이 안내하는 동작 |
|---|---|
| 개념·공식 | 존재 이유, 작동 원리, 중간 전개, 기호·단위·적용 조건 설명 |
| 개인화 | 선행지식, 키워드 로드맵, 목적별 깊이와 도움 수준 조절 |
| 평가 | 능동적 인출, 출제 전 검산, 평가 전 정답 비공개 |
| 적응형 교정 | 최초 오류 분리 → 최소 보충 → 원문제 복귀 → 재검증 |
| 기록 | 인지 상태, Level 0~6 수행 숙련도, 진도와 성취 지표 구분 |
| 장기 학습 | 직후·1·3·7·14·30일 복습을 상황에 맞게 조정 |
| 시간·효율 | 유형별 속도·난이도·비숙련도·집중 밀도로 시간 범위 예측, Learning ROI |
| 학습 모드 | 빠른 답변·개념·시험·실습·평가·연구·메타학습·종합관리·영상·실험 |
| 확장 환경 | 손글씨 채점·태블릿/S펜·HyperFrames/Remotion 요구사항과 대체 전략 |

필기 UI, OCR, 영상 렌더러, 대시보드 서버, 자동 알림은 이 저장소에서 실행되는 기능이 아닙니다. 실제 도구가 지원되는 환경에서만 구현·실행 여부를 확인합니다.

## 6. Learning Lab 아키텍처

```mermaid
flowchart TD
    C[통합 원본 learning-lab-core.md] --> B[표준 라이브러리 빌드]
    B --> R[20개 섹션 추출 reference]
    R --> S[SKILL.md 요청별 선택]
    B --> P[ChatGPT 배포와 범용 프롬프트]
    T[별도 시간 모델 원본] --> B
    I[플랫폼 실행 지침] --> B
    B --> Z[ZIP와 SHA-256 매니페스트]
```

학습 규칙의 기준은 [통합 원본](skills/learning-lab/references/learning-lab-core.md)입니다. reference는 원본 섹션을 그대로 추출하고, 배포용 코어는 원본과 바이트 단위로 일치합니다. [설계 문서](docs/architecture.md)와 [원문 분석·변경 기록](docs/source-analysis.md)을 참고하세요.

## 7. 학습 운영 흐름

```mermaid
flowchart LR
    G[목표와 선행지식] --> E[설명과 예제]
    E --> P[독립 수행]
    P --> A[풀이와 최초 오류 분석]
    A --> W[취약점 보충]
    W --> P2[원래 문제 재검증]
    P2 --> M[근거 기반 숙련도 갱신]
    M --> R[지연 인출과 전이]
    R --> G
```

단순 질문에는 이 전체 흐름을 강제하지 않습니다. [학습 흐름](docs/learning-workflow.md)에서 모드별 적용을 볼 수 있습니다.

## 8. 지원 플랫폼

| 플랫폼 | 제공 방식 |
|---|---|
| ChatGPT 프로젝트 | 파일 업로드 + 프로젝트 지침 복사 |
| Codex | 표준 Skill 폴더를 로컬 검색 경로에 설치 |
| Claude Code | 표준 Skill 폴더를 로컬 스킬 경로에 설치 |
| 기타 AI | 핵심 파일 첨부 또는 통합 프롬프트 복사 |

설치 경로는 [공식 문서 확인 기록](docs/official-sources.md)에 근거합니다. 실제 계정·기기의 설치와 동작 검증은 별도로 필요합니다. [호환성](docs/platform-compatibility.md)을 확인하세요.

## 9. 빠른 시작

1. [ChatGPT ZIP](dist/learning-lab-chatgpt.zip)을 내려받고 압축을 풉니다. 개별 파일도 위 링크에서 받을 수 있습니다.
2. ChatGPT에 프로젝트를 만들고 `learning-lab-core.md`를 소스로 업로드합니다.
3. `PROJECT_INSTRUCTIONS.md` 내용을 프로젝트 설정의 지침에 붙여 넣습니다.
4. 프로젝트 안에서 새 대화를 시작합니다.

```text
전자기학에서 가우스 법칙이 왜 필요한지 알려줘.
```

개발 환경 없이 사용할 수 있습니다. [빠른 시작 안내](docs/quick-start.md)에서 적용 여부 확인까지 진행하세요.

## 10. ChatGPT 프로젝트 설치 방법

프로젝트의 **⋯ → Project settings → Instructions**에 [프로젝트 지침](platforms/chatgpt/PROJECT_INSTRUCTIONS.md)을 등록합니다. 업로드 파일과 지침은 별개입니다. 시간 예측이 필요하면 `study-time-model.md`도 업로드합니다. 새 버전에서는 오래된 파일과 지침을 함께 교체하세요. 상세 화면 흐름은 [ChatGPT 안내](platforms/chatgpt/README.md)에 있습니다.

## 11. Codex Skill 설치 방법

저장소 루트에서 프로젝트 단위로 설치합니다. 대상에 동명 폴더가 있으면 먼저 백업·비교하세요.

```sh
mkdir -p .agents/skills
cp -R skills/learning-lab .agents/skills/
```

사용자 단위 경로는 `~/.agents/skills/learning-lab/`입니다. CLI/IDE에서 `/skills`로 확인하고 `$learning-lab`으로 호출합니다. [Codex 안내](platforms/codex/README.md).

## 12. Claude Code Skill 설치 방법

```sh
mkdir -p .claude/skills
cp -R skills/learning-lab .claude/skills/
```

사용자 단위 경로는 `~/.claude/skills/learning-lab/`입니다. `/learning-lab`으로 호출합니다. [Claude Code 안내](platforms/claude/README.md).

## 13. 기타 AI 사용 방법

코어 파일과 [범용 실행 지침](platforms/universal/SYSTEM_PROMPT.md)을 함께 제공합니다. 파일 첨부가 없으면 [통합 프롬프트](dist/universal/learning-lab-system-prompt.md)를 복사합니다. 입력 제한이 있으면 관련 섹션만 제공하고 미제공 부분의 자동 적용을 기대하지 않습니다. [범용 안내](platforms/universal/README.md).

## 14. 활용 사례

- [짧은 용어 질문](examples/quick-answer.md), [개념과 가우스 법칙](examples/conceptual-learning.md)
- [공식 유도](examples/mathematics-learning.md), [시험 준비](examples/exam-preparation.md)
- [실무 프로젝트](examples/practical-learning.md), [논문 분석](examples/research-learning.md)
- [손글씨 오답 분석과 원문제 복귀](examples/problem-solving.md)
- [메타인지 평가](examples/metacognitive-assessment.md), [공부시간 예측](examples/study-time-estimation.md)

모든 예시는 가상 입력과 기대 동작이며 실제 플랫폼 평가 통과 기록이 아닙니다.

## 15. 프로젝트 디렉터리 구조

```text
learning-lab/
├── README.md / README.en.md / AGENTS.md
├── LICENSE / CHANGELOG.md / CONTRIBUTING.md / VERSION
├── skills/learning-lab/
│   ├── SKILL.md
│   └── references/             # 코어 + 20개 파생 모듈 + 시간 모델
├── platforms/                 # chatgpt, codex, claude, universal
├── docs/                      # 가이드·설계·출처·원문 보존·검증 보고
├── examples/                  # 9가지 사용 예시
├── templates/                 # Markdown 5개, YAML 4개
├── tests/                     # 행동 명세와 Python 도구 회귀 테스트
├── scripts/                   # build.py, validate.py
└── dist/                      # 플랫폼 파일, 두 ZIP, manifest.json
```

전체 파일 목록은 [repository-tree](docs/repository-tree.md)에 있습니다. 기존 한글 원본 파일은 로컬에 보존하며 Git에서 제외합니다. 공개 보존본은 `docs/source-archive/`의 영문 이름을 사용합니다.

## 16. 버전 관리 방법

[VERSION](VERSION)이 패키지 버전의 기준입니다. MAJOR는 핵심 아키텍처·호환성 변경, MINOR는 학습 기능·전략 추가, PATCH는 오류·문서·세부 규칙 보완입니다. 원본 또는 버전을 바꾸면 빌드하고 검증합니다.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/validate.py
python3 -m unittest discover -s tests -p 'test-*.py'
```

Python 3.10 이상과 표준 라이브러리만 사용합니다. 빌드는 동일 입력에서 동일 파일·ZIP을 만듭니다. [개발자 안내](docs/developer-guide.md), [CHANGELOG](CHANGELOG.md).

## 17. 기여 방법

실패한 입력과 기대 동작을 개인 정보 없는 예제로 제안해 주세요. 학습 규칙은 통합 원본에서 수정하고 배포본은 빌드로 갱신합니다. [CONTRIBUTING](CONTRIBUTING.md)에 검증과 PR 작성 기준이 있습니다.

## 18. 라이선스

[MIT License](LICENSE)로 누구나 사용·복사·수정·병합·공개·재배포·재라이선스·판매할 수 있습니다. 상업적 이용도 가능합니다. 사본 또는 실질적인 부분을 배포할 때 저작권 고지와 라이선스 허가문을 포함해야 합니다. 무보증으로 제공합니다. 개인 실명 대신 `Learning Lab contributors`로 고지합니다.

이 허가는 이 저장소의 프로젝트 자료에 적용됩니다. 별도로 가져오는 교재·논문·기출문제의 권리까지 부여하지 않습니다.

## 19. 플랫폼 제약 및 주의사항

프로젝트 파일이 모든 대화에서 전문 로딩된다고 보장하지 않습니다. 새 대화에서 실제 접근 가능한 자료와 버전을 확인하세요. 접근 실패 시 관련 파일을 직접 첨부할 수 있습니다. 기록 저장·알림·이미지 판독·영상 생성은 플랫폼별 지원 확인이 필요합니다. 미측정 확신도·시간·숙련도를 실제 값처럼 쓰지 않습니다.

구조 검사는 AI 응답 품질을 증명하지 않습니다. [검증 보고](docs/verification-report.md)에 실제 실행 결과와 미검증 항목을 구분했습니다. 개인정보·학습 기록·인증 정보는 공개 저장소에 넣지 마세요. 패턴 검사만으로 모든 개인정보를 식별할 수는 없습니다.

## 20. 향후 개발 로드맵

- 실제 플랫폼별 새 대화·스킬 호출 행동 평가와 실패 사례 축적
- 동의한 익명 데이터로 시간 예측 모델 보정과 효과 검증
- 지침 준수도를 측정하는 외부 모델 평가 도구 검토
- 별도 프로젝트로 태블릿 필기·제출 UI와 저장 계층 구현 검토
- 실제 버전 검증을 거친 영상 엔진 연동 및 플러그인 배포 검토

위 항목은 계획이며 구현·제공을 보장하는 기능 목록이 아닙니다. GitHub 게시 준비는 [배포 안내](docs/developer-guide.md)를 참고하세요.
