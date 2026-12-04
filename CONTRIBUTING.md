# 기여 방법

오개념, 지침 충돌, 플랫폼 변경, 실제 실패 사례를 재현 가능한 입력과 함께 제안해 주세요. 개인 학습 기록 대신 익명화한 가상 예시를 사용합니다.

1. 통합 학습 규칙은 [core](skills/learning-lab/references/learning-lab-core.md)를 수정합니다. 단순 reference 수정은 다음 빌드에서 사라집니다.
2. 플랫폼 정보는 공식 문서 URL과 확인 날짜를 [official-sources](docs/official-sources.md)에 기록합니다.
3. 동작이 바뀌면 [행동 테스트](tests/instruction-test-cases.md)와 CHANGELOG를 함께 수정합니다. 실제 실행 결과와 기대 동작을 구분합니다.
4. `python3 scripts/build.py`, `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -p 'test-*.py'`를 실행합니다.
5. PR에는 문제·변경 후 행동·실행한 검증·남은 한계를 적습니다.

MAJOR는 핵심 아키텍처 또는 호환성 변경, MINOR는 학습 기능·전략 추가, PATCH는 오류·문서·세부 규칙 보완에 사용합니다. `VERSION` 갱신 후 빌드하고 플랫폼 지침의 버전도 확인합니다.

본 프로젝트는 [MIT](LICENSE)입니다. 기여자는 자신의 변경 사항을 같은 라이선스로 제공할 권한이 있어야 합니다. 제3자 교재·유료 논문·기출 원문은 권리를 확인하지 않고 넣지 않습니다. 이 라이선스는 외부 학습 자료에 자동 적용되지 않습니다.
