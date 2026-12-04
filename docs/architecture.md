# 아키텍처

Learning Lab은 실행 앱과 분리된 지침 패키지다. [SKILL.md](../skills/learning-lab/SKILL.md)는 역할·필수 원칙·모드 선택·reference 라우팅·결과 검증만 담는다. 전체 원문을 본문에 복제하지 않는다.

학습 규칙의 편집 원본은 [learning-lab-core.md](../skills/learning-lab/references/learning-lab-core.md)다. [build.py](../scripts/build.py)의 MODULES 매핑은 0~52절과 Appendix A를 20개 모듈에 배정한다. 선택한 섹션은 제목·본문·세부 목록·예제까지 그대로 이어 붙인다. 여러 목적에 공통인 섹션은 여러 모듈에 나타날 수 있으나 항상 하나의 원본에서 생성된다.

별도로 제공된 [study-time-model.md](../skills/learning-lab/references/study-time-model.md)는 시간 모델의 편집 원본이다. 코어 14절의 공식과 일치하며 추가 예시 계수를 제공한다. 플랫폼 지침은 짧은 실행 계약으로 `platforms/`에서 관리한다. 세부 학습 규칙을 거기에 독립적으로 추가하지 않는다.

배포용 ChatGPT 코어는 원본과 바이트 단위로 같고 프로젝트 지침은 플랫폼 입력과 같다. 범용 배포본은 실행 지침과 코어를 결합한다. 두 ZIP은 고정 순서·고정 시각·권한·무압축으로 만들어 플랫폼별 압축 라이브러리 차이도 줄인다. manifest.json은 버전·원본 해시·모듈별 섹션·생성 파일 해시를 담는다. 자기 자신은 해시 목록에서 제외한다.

`docs/source-archive/`는 최초 반입 원문의 보존본이다. 실행 원본이 아니며 수정하지 않는다. 최초 버전에서는 코어의 frontmatter 버전만 바뀌었는지 자동 비교한다. 이후 버전의 의도적인 규칙 수정은 CHANGELOG와 행동 평가를 통해 추적한다.

모듈이 긴 경우 관련 원문 절을 찾아 읽는다. 특히 모션그래픽·태블릿 모듈은 상세 규격 보존을 위해 길다. 미지원 도구는 원문 0.4절·27.3절·47.3절의 대체 전략을 따른다.
