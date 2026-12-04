# 개발자 안내

Python 3.10 이상을 사용한다. 외부 의존성·패키지 설치·API 키가 필요 없다. 네트워크 없이 빌드와 구조 검사를 수행한다.

## 편집 위치와 빌드

학습 규칙은 [core](../skills/learning-lab/references/learning-lab-core.md), 별도 시간 모델은 [study-time-model](../skills/learning-lab/references/study-time-model.md), 실행 요약은 `platforms/`와 `SKILL.md`에서 관리한다. 원본에 없는 학습 규칙을 빌드 코드로 추가하지 않는다.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 scripts/validate.py
python3 -m unittest discover -s tests -p 'test-*.py'
```

첫 명령은 파생 reference·배포 파일·ZIP·매니페스트를 생성한다. `--check`는 수정 없이 오래되거나 누락된 결과를 보고한다. 동일 입력이면 ZIP까지 동일한 바이트를 만든다. 실패 시 종료 코드는 1이다.

검증은 필수 파일, 이 저장소가 사용하는 단순 YAML frontmatter, 로컬 Markdown 링크·앵커, 버전, 분류 수, 섹션 범위, 원문 보존, 생성 파일 일치, 대표 개인정보 패턴을 확인한다. 범용 YAML 파서나 외부 URL의 온라인 검사기는 아니다. 자동 개인정보 검사는 값 자체를 출력하지 않는다.

## 버전과 원문 보존

`VERSION`을 바꾼 뒤 빌드하면 코어와 SKILL 메타데이터를 맞춘다. 플랫폼 지침의 버전도 빌드가 동기화한다. CHANGELOG와 사람용 안내를 검토하고 행동 테스트를 갱신한다. 최초 버전의 원문 보존본과 해시는 이후에도 수정하지 않는다. 버전이 올라간 뒤 의도적으로 코어를 바꾸는 것은 허용되며 변경 근거를 남긴다. 기존 섹션 구조를 바꾸는 MAJOR 변경에서는 MODULES와 검증 기준도 함께 갱신한다.

`build.py`의 MODULES가 모듈별 번호 매핑이다. 별도 reference-map 파일을 중복 관리하지 않는다. `dist/manifest.json`은 generated SHA-256과 섹션 매핑을 공개한다. 배포 ZIP에는 MIT LICENSE가 포함된다. 저장소의 개인정보·환경 파일·Git 메타데이터는 ZIP에 포함하지 않는다.

## GitHub에 업로드하기

실제 원격 저장소 주소는 아직 없다. GitHub에서 승인한 계정으로 빈 저장소를 만든 뒤, 그 화면의 실제 URL을 복사한다. README·LICENSE를 원격에서 중복 초기화하지 않으면 충돌을 줄일 수 있다. 아래 명령은 사용자가 게시를 결정한 후 직접 실행한다.

```sh
git status --short
git add README.md README.en.md AGENTS.md LICENSE CHANGELOG.md CONTRIBUTING.md VERSION .gitignore skills platforms docs examples templates tests scripts dist
git diff --cached --stat
git diff --cached
git commit -m "Package Learning Lab 3.1.0"
```

기존 Git 저장소가 없다면 먼저 `git init -b main`을 실행한다. 다음에는 `git remote add origin` 뒤에 GitHub가 제공한 **실제 저장소 URL**을 입력하고, `git push -u origin main`을 실행한다. 예시용 가짜 원격 주소는 제공하지 않는다. 공개 전 staged 변경에서 개인 정보와 외부 저작물 포함 여부를 검토한다.

현재 작업은 원격 생성·push·공개 설정 변경을 수행하지 않는다. 로컬 패키징과 원격 게시를 구분한다. 아직 스킬을 실제 계정에 설치하거나 UI·영상·실기기 테스트를 수행하지 않았다.
