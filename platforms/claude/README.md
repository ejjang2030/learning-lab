# Claude Code에서 설치하기

2026-12-05 확인한 [Claude Code 공식 Skills 문서](https://code.claude.com/docs/en/skills)를 기준으로 한다. 아래는 로컬 Claude Code용이며 Claude 웹·Cowork·클라우드의 설치를 대신하지 않는다.

내려받은 저장소 루트에서 프로젝트 단위로 설치한다.

```sh
mkdir -p .claude/skills
cp -R skills/learning-lab .claude/skills/
```

모든 로컬 프로젝트에서 쓰려면 대신 사용자 경로에 설치한다.

```sh
mkdir -p "$HOME/.claude/skills"
cp -R skills/learning-lab "$HOME/.claude/skills/"
```

기존 디렉터리가 있으면 먼저 백업·비교하고 갱신한다. `SKILL.md`만 복사하지 말고 `references/`도 포함한다. 프로젝트 루트에서 Claude Code를 열고 `/` 메뉴에서 스킬이 나타나는지 확인한다.

```text
/learning-lab 선형대수의 고유벡터를 개념부터 이해하고 싶어.
```

관련 학습 의도에서는 자동 호출도 가능하다. 명시 호출에 성공하면 읽은 지침과 필요한 reference를 확인하고 [활성화 테스트](../../tests/skill-activation-tests.md)를 수행한다. 실제 Claude Code 설치·호출은 이 작업에서 실행하지 않았다.

같은 이름이 개인/프로젝트/관리 범위에 있으면 우선순위에 따라 다른 사본이 선택될 수 있다. 업데이트 후 경로와 버전을 확인하고 필요하면 새 세션을 시작한다. 클라우드는 로컬 개인 폴더를 읽지 않으므로 공식 문서의 별도 배포 방식을 확인한다. 이 저장소는 계정 동기화나 마켓플레이스 플러그인을 설정하지 않는다.
