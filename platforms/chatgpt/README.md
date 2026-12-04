# ChatGPT 프로젝트에서 사용하기

개발 도구나 스킬 설치 없이 사용할 수 있다. 아래 절차는 2026-12-05 확인한 [공식 프로젝트 안내](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)를 기준으로 한다. 메뉴 위치는 앱과 계정에 따라 달라질 수 있다.

1. GitHub에서 [핵심 파일](../../dist/chatgpt/learning-lab-core.md)을 연 뒤 **Download raw file**로 저장한다. 메뉴가 다르면 Raw 내용을 텍스트 편집기에 붙여 `.md`로 저장한다. 전체 패키지는 [ZIP](../../dist/learning-lab-chatgpt.zip)을 내려받아 압축 해제한다.
2. ChatGPT의 Projects에서 새 프로젝트를 만든다. 이름은 Learning Lab처럼 구분하기 쉽게 정한다.
3. 프로젝트의 소스/파일 추가에서 `learning-lab-core.md`를 업로드한다. ZIP 자체를 업로드하지 않는다.
4. [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) 내용을 전부 복사한다. 프로젝트의 **⋯ → Project settings → Instructions**에 붙여 넣고 저장한다. 파일 업로드만으로 실행 지침 등록을 대신하지 않는다.
5. 프로젝트 **안에서 새 대화**를 만들고 `가우스 법칙이 왜 필요한지 알려줘`처럼 질문한다.
6. `참조 가능한 핵심 지침 파일명과 버전을 말하고, 단순 질문에는 어떻게 답할지 설명해 줘`로 확인한다. 실제 파일에 근거한 버전 `3.1.0`과 관련 규칙을 확인한다. 모델의 자기 보고만으로 전체 지침 적용을 증명할 수는 없다.

시간 예측에는 패키지의 `study-time-model.md`, 기록 활용에는 필요한 비공개 개인 기록만 선택 업로드한다. 공개 저장소에는 올리지 않는다. 일반 사용자는 20개 reference를 모두 업로드할 필요가 없다.

업데이트는 새 배포본의 VERSION/CHANGELOG를 확인하고, 프로젝트에서 이전 핵심 파일을 제거한 다음 새 파일을 업로드한다. 같은 이름의 중복 파일을 남기지 않고 지침 내용도 새 버전으로 바꾼다. 기존 기록을 먼저 보관하고 새 대화에서 적용을 다시 확인한다.

프로젝트 지침과 소스는 문맥으로 사용되지만 모든 파일 전문이 매번 로딩되는 것은 아니다. 파일 접근 실패 시 해당 파일 또는 관련 부분을 대화에 직접 첨부한다. 로컬 저장소 상대 링크의 파일을 자동으로 가져오지 않는다. 지속 기억·검색·이미지 분석·도구·업로드 한도는 요금제와 설정에 달려 있다. 상세 한도는 [공식 파일 안내](https://help.openai.com/en/articles/8555545-file-uploads-faq)에서 확인한다.

실제 계정 UI에서 설치·새 대화 검증은 아직 수행하지 않았다. [호환성 표](../../docs/platform-compatibility.md)와 [문제 해결](../../docs/troubleshooting.md)을 참고한다.
