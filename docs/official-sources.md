# 공식 자료 확인 기록

확인일: 2026-12-05 (Asia/Seoul). 실제 본문을 열어 확인했다. 기능은 버전·계정·관리 정책에 따라 달라지며 아래 확인은 실계정 설치 테스트가 아니다.

| 공식 자료 | 확인에 사용한 내용 |
|---|---|
| [Agent Skills specification](https://agentskills.io/specification) | 필수 name/description, 메타데이터 제약, 폴더 이름 일치, reference의 점진적 로딩 |
| [OpenAI Build skills](https://learn.chatgpt.com/docs/build-skills) | `.agents/skills` 저장소/사용자 경로, 명시·자동 호출, `/skills`, 변경 발견과 재시작, 플러그인 배포 권장 |
| [기존 Codex Skills 주소](https://developers.openai.com/codex/skills/) | 위 Build skills로 이동함을 확인 |
| [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | 프로젝트 생성, 파일 추가, 설정 지침, 프로젝트 범위, 도구와 업로드 제한 |
| [ChatGPT file uploads](https://help.openai.com/en/articles/8555545-file-uploads-faq) | 첨부 파일 활용과 계정별 제약의 확인 경로 |
| [Claude Code Skills](https://code.claude.com/docs/en/skills) | 개인/프로젝트 경로, `/이름` 호출, 자동 선택, 로컬과 클라우드 차이 |
| [SPDX MIT](https://spdx.org/licenses/MIT.html) | 사용자 선택에 따른 표준 MIT 허가문과 고지 유지 조건 |
| [GitHub commit email](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address) | 저장소별 작성자 이메일 설정, noreply 주소, 기존 커밋에는 소급되지 않는 점 |

학습 방법론 자체의 효과, HyperFrames API, Remotion API, 태블릿 입력, 손글씨 판독의 실제 정확도는 이번 공식 문서 확인 범위에 포함하지 않았다. 향후 실제 기능을 구현할 때 해당 버전의 공식 문서를 확인한다.
