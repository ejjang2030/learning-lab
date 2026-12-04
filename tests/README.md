# 검증 방법

구조·생성물 검사는 `python3 scripts/validate.py`, 재현성·변조 탐지 회귀 검사는 `python3 tests/test-tooling.py`로 실행한다. 네트워크나 외부 모델 호출이 없다. 임시 디렉터리를 사용하므로 사용자 학습 기록을 수정하지 않는다.

[지침 케이스](instruction-test-cases.md)는 실제 AI 출력의 평가 명세다. [활성화 테스트](skill-activation-tests.md)는 호스트의 검색·호출을 포함한다. [기대 행동](expected-behaviors.md)은 채점 기준과 기록 형식을 정의한다. 이 문서를 작성한 것은 평가 실행이 아니다.

보고서는 [verification-report](../docs/verification-report.md)에 실제 명령·결과·범위를 기록한다. 새 테스트 결과를 기록할 때 가상의 성공 로그를 넣지 않는다. 모델·앱 버전과 적용된 지침 버전을 분리하고 실패·미실행·부분 성공을 구분한다.
