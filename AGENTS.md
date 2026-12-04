# Repository agent guide

Learning Lab은 학습 지침 패키지다. 저장소 개발 요청에는 결과물을 제작하고 모든 코딩 작업을 학습 모드로 전환하지 않는다.

- 핵심 학습 규칙의 유일한 편집 원본은 `skills/learning-lab/references/learning-lab-core.md`다. 추가 시간 모델 원본은 같은 폴더의 `study-time-model.md`다.
- 파생 reference와 `dist/`는 직접 수정하지 않는다. `scripts/build.py`의 섹션 매핑으로 생성한다. 플랫폼 실행 지침은 `platforms/`에서 관리한다.
- 학습 의미를 바꾸면 원본, 라우팅, 행동 테스트, CHANGELOG를 함께 검토한다. 7가지 목적·9가지 역량·20가지 정보 유형·독립된 평가 축을 보존한다.
- `VERSION`을 SemVer의 기준으로 사용한다. 빌드 후 `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -p 'test-*.py'`를 실행한다.
- 구조 검사 성공을 AI 응답 품질이나 실기기 필기·영상 테스트 통과로 표현하지 않는다.
- 문서는 한국어, 새 이름은 영문 kebab-case를 쓴다. README.md, README.en.md, AGENTS.md, SKILL.md, LICENSE, VERSION, CHANGELOG.md, CONTRIBUTING.md, PROJECT_INSTRUCTIONS.md, SYSTEM_PROMPT.md는 명시된 관례 예외다.
- 개인 이름·계정·실제 학습 기록·기기 경로·인증 정보는 배포하지 않는다. 예시는 가상으로 작성한다. MIT 고지는 개인 이름 대신 프로젝트 기여자 집합을 사용한다.
- 기존 사용자 파일을 먼저 읽고 영향을 확인한다. GitHub 생성·push·공개 설정 변경은 별도 사용자 승인이 필요하다.

자세한 유지보수는 [developer-guide](docs/developer-guide.md), 학습 실행은 [SKILL](skills/learning-lab/SKILL.md)을 따른다.
