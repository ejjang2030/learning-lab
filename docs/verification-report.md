# 작업 결과 및 검증 보고

기준 버전: **3.1.0** · 확인일: **2026-12-05 (Asia/Seoul)**

## 생성 결과

[한국어 README](../README.md), [영어 README](../README.en.md), [전체 디렉터리 구조](repository-tree.md)에 실제 파일과 사용 방법을 정리했다. 공개 대상 파일은 86개이며 기존 한글 원본 2개·Git 메타데이터·캐시·개인 설치 사본은 이 수에 포함하지 않는다.

| 구성 | 실제 결과 |
|---|---|
| 통합 코어 | 원문 0~52의 53개 번호 섹션과 Appendix A 전체 |
| Skill | SKILL.md, 20개 파생 reference, 코어와 별도 시간 모델 |
| 플랫폼 | ChatGPT·Codex·Claude Code·범용 AI 안내와 실행 지침 |
| 사용자 자료 | 9개 활용 예제, Markdown 5개·YAML 4개 템플릿 |
| 평가 자료 | 지침 행동 24개 케이스, 활성화 10개 시나리오, 채점 기준 |
| 도구 | 표준 라이브러리 build.py·validate.py, 13개 회귀 테스트 |
| 배포 | ChatGPT 파일 4개, 범용 통합 프롬프트, 두 ZIP, SHA-256 매니페스트 |
| 보존 | 영문 이름의 원문 2개와 원문 해시·경로 추적 JSON |

ChatGPT는 [dist/chatgpt](../dist/chatgpt/README.md) 또는 [ZIP](../dist/learning-lab-chatgpt.zip), Agent Skill은 [SKILL](../skills/learning-lab/SKILL.md) 또는 [Skill ZIP](../dist/learning-lab-skill.zip)을 사용한다. 범용 AI는 [통합 프롬프트](../dist/universal/learning-lab-system-prompt.md)를 사용한다.

## 핵심 설계와 구조 조정

통합 원본의 Single Source of Truth를 유지하고 모든 파생 모듈은 관련 원문 섹션을 그대로 추출한다. SKILL.md는 필수 원칙과 상황별 라우팅만 포함한다. ChatGPT 코어는 원본과 같은 바이트이며 실행 지침은 짧게 분리했다. 범용 프롬프트는 실행 지침과 전체 코어를 결합한다.

기본 구조에 `study-time-model.md`를 추가했다. 실제 폴더에 별도 제공된 시간 예측 문서를 누락하지 않기 위해서다. `docs/source-archive/`, 출처·분석·구조·검증 문서, 회귀 테스트, 배포 ZIP과 매니페스트도 검증과 유지보수를 위해 추가했다. 모듈 섹션 매핑은 build.py 한 곳에 두고 별도 중복 설정 파일은 만들지 않았다.

원래 한글 파일 2개는 삭제·덮어쓰기 없이 로컬 보존하고 .gitignore로 제외했다. 공개 보존본에는 영문 이름을 사용한다. README·SKILL 등 명시된 관례 이름을 제외한 새 파일은 영문 kebab-case다. 회귀 테스트도 `test-tooling.py`로 유지하고 Python unittest 자동 검색 대신 직접 실행한다.

## 기존 지침 변경과 누락 확인

코어의 학습 본문·세부 규칙·예제·목록·부록은 모두 원문과 동일하다. 변경은 YAML frontmatter 버전 `3.1` → `3.1.0`뿐이다. 별도 시간 모델은 전체를 그대로 보존했다. 버전 3.1.0에서는 원문 SHA-256과 전체 바이트 비교를 자동 검사한다.

중복·충돌은 원문 0절 및 Appendix A.3의 해석 계약을 사용하며 새 학습 규칙을 빌드에서 추가하지 않았다. 7가지 목적·9가지 역량·20가지 정보 유형과 모든 섹션이 유지되는지 검사했다. [원문 분석](source-analysis.md)에 요구사항별 위치와 해석을 기록했다. 제공되지 않은 과거 3.0·확장 txt 자체와의 독립 대조는 미실행이다.

## 실제 실행한 검증

| 명령/검사 | 결과와 범위 |
|---|---|
| `python3 scripts/build.py` | 32개 생성/버전 동기화 대상 처리, 최종 반복 실행 변경 0개 |
| `python3 scripts/build.py --check` | 32개 모두 입력과 일치, 종료 코드 0 |
| `python3 scripts/validate.py` | 필수 파일·메타데이터·상대 링크/앵커·버전·원문 보존·생성물·대표 개인정보 패턴 검사 통과 |
| `python3 tests/test-tooling.py -v` | 실제 13개 실행, 모두 통과 |
| skill-creator의 `quick_validate.py` | Skill is valid 결과 확인 |
| 배포 ZIP 검사 | 두 ZIP의 허용 목록·참조 파일·LICENSE·고정 메타데이터 확인, 개인정보 패턴 검출 0건 |

회귀 테스트는 원문 섹션의 그대로 추출, 전체 섹션 누락 거부, 동일 입력/ZIP 바이트 재현성, 변조된 결과 탐지, 오래된 산출물 탐지, 깨진 상대 링크·앵커, 한글·중복 제목, 잘못된 메타데이터 거부, 버전 전파, manifest 해시, Skill ZIP reference 완전성, 개인정보 보고의 값 비노출을 검증한다.

초기 링크 검사에서 아직 작성 중인 구조·검증 문서 링크 6건을 발견해 문서 작성으로 해결했다. 초기 unittest 자동 검색은 kebab-case 파일을 건너뛰어 0개를 실행했으므로 성공으로 집계하지 않았다. 문서의 명령을 직접 실행으로 바꾸고 실제 13개 결과를 확인했다.

## AI 행동·플랫폼 미검증 범위

24개 행동 케이스와 10개 활성화 시나리오는 명세만 작성했으며 실제 ChatGPT·Codex·Claude Code에서 실행하지 않았다. 구조 검사 성공을 그 평가 통과로 표시하지 않는다.

규칙 발췌를 직접 제공한 한 번의 텍스트 응답 점검에서는 확신도와 장기 기억 수치 생성을 피하는 동작을 관찰했다. 전체 스킬을 로딩한 테스트나 자동 활성화 검증은 아니며 [제한된 독립 검토 기록](../tests/review-notes.md)에 범위를 남겼다.

계정별 설치·프로젝트 새 대화의 자료 접근·이미지 판독·실제 손글씨·S펜/palm rejection·영상 렌더링·장기 학습 효과·시간 모델의 예측 정확도는 미검증이다. 현재 저장소는 실행 앱·필기 UI·자동 알림·영구 저장·OCR·영상 엔진을 제공하지 않는다. [호환성](platform-compatibility.md)과 [공식 확인 출처](official-sources.md)를 확인한다.

## 개인정보와 라이선스

사용자 요청에 따라 개인 이름·계정명·절대 로컬 경로·실제 학습 기록을 공개 문서에 넣지 않았고 예제·테스트는 가상 자료를 사용했다. 이메일·휴대전화·개인 홈 경로·대표 인증 토큰 패턴은 공개 텍스트와 배포 ZIP에서 검출되지 않았다. 패턴 검사는 모든 개인정보를 알아내는 보장은 아니며 Git 작성자 메타데이터와 플랫폼 계정 설정의 익명화를 수행하지 않는다.

사용자가 누구나 변형·재배포할 수 있도록 명시해 [MIT License](../LICENSE)를 적용했다. 개인 실명 대신 `Learning Lab contributors`로 고지했다. 수정·재배포·상업 이용은 허용하며 재배포물에 저작권 고지와 허가문을 유지해야 한다. 권리가 확인되지 않은 외부 교재·기출·유료 논문은 넣지 않았다.

## 설치와 게시

ChatGPT는 코어 파일을 소스에 업로드하고 PROJECT_INSTRUCTIONS.md 내용을 프로젝트 설정에 붙인 뒤 프로젝트 안에서 새 대화를 시작한다. Codex는 전체 스킬 폴더를 `.agents/skills/learning-lab/` 또는 사용자 동명 경로에, Claude Code는 `.claude/skills/learning-lab/` 또는 사용자 동명 경로에 복사한다. 각각 `$learning-lab`, `/learning-lab`으로 명시 호출한다. 상세 경로·확인은 [ChatGPT](../platforms/chatgpt/README.md), [Codex](../platforms/codex/README.md), [Claude Code](../platforms/claude/README.md)를 따른다.

GitHub 저장소 생성·원격 push·공개 설정 변경은 수행하지 않았다. 작업 중 확인한 기존 원격 설정은 변경하지 않았다. 게시를 결정하면 실제 원격 목적지와 staged 내용, Git 작성자 정보를 확인하고 [개발자 안내](developer-guide.md)의 명령으로 업로드한다. 새로운 승인 요청이나 가짜 원격 URL을 만들지 않았다.

추천 커밋 메시지는 `feat: package Learning Lab 3.1.0`이다. 생성된 문서·지침·코드·배포물을 하나의 일관된 변경으로 스테이징하고 diff를 확인한 뒤 커밋한다. 개인 이메일 노출을 피하려면 먼저 GitHub의 noreply 주소를 저장소 작성자 이메일로 설정한다. 실제 커밋은 수행하지 않았다.

사용자가 추가로 정할 사항은 실제 게시 대상·공개 시점과 필요한 실계정 행동 평가 범위다. MIT 선택과 비개인명 고지는 반영 완료했다.
