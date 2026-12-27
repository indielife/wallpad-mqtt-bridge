# Contributing guide

이 레포에 기여할 때 지키는 규칙을 산출물별로 묶었습니다.

- [Commit messages](#commit-messages)
- [Documentation](#documentation)
- [Branches](#branches)
- [Pull Request](#pull-request)
- [Untracked file references](#untracked-file-references)
- [Issues](#issues)
- [Releases](#releases)

## Commit messages

### Commit message structure

```text
<emoji> <type>(<scope>): <subject>

<body>

<footer>
```

### Commit message subject

- **형식:** `<emoji> <type>(<scope>): <subject>`
- **이모지:** 유니코드 직접 사용 — 콜론 코드(`:sparkles:`) 사용 금지
- **scope:** 변경 대상 모듈 또는 파일명 기준.
  일반 커밋은 생략 가능하며 PR 제목은 필수
- **길이:** 영문 기준 50자 이하
- **subject:** 한국어, 명령조(예: `~ 추가`, `~ 수정`), 끝에 온점 금지

#### Types and emojis

| 이모지 | 타입 | 용도 |
|--------|------|------|
| ✨ | `feat` | 새로운 기능 추가 |
| 🐛 | `fix` | 버그 수정 |
| 📝 | `docs` | 문서 수정 |
| ♻️ | `refactor` | 코드 리팩토링 (기능 변화 없음) |
| ✅ | `test` | 테스트 코드 추가 및 수정 |
| 🔧 | `config` | 설정 변경, 패키지 관리 |
| 🧹 | `chore` | 기타 변경사항 |
| 🚀 | `deploy` | 배포 관련 |
| 🎉 | `init` | 프로젝트 초기화 |
| ⚡️ | `perf` | 성능 개선 |
| 🔥 | `dump` | 코드 또는 파일 삭제 |
| 🎨 | `style` | 스타일 및 포맷팅 |
| 🚧 | `wip` | 작업 중 (WIP) |

#### Valid examples

```
✨ feat(pipeline): KPI 배치 정규화 단계 추가
🐛 fix(model): PM 지표 누락 엣지 케이스 처리
♻️ refactor(etl): pandas groupby를 polars로 교체
🔧 config(pre-commit): commitizen 훅 설정 추가
```

#### Invalid examples

```
# ❌ 이모지 누락
feat: 로그인 기능 추가

# ❌ 콜론 코드 사용
:sparkles: feat: 새 기능 추가

# ❌ 제목에 이슈 번호 포함
🔧 config: config.yaml 마이그레이션 (#67)
```

### Commit message body

본문은 나중에 `git log`나 `git blame`으로 커밋 하나만 보는 사람과 에이전트가
변경 이유를 알 수 있게 작성합니다.
오타 수정처럼 제목만으로 이유가 분명하면 생략합니다.

- 제목과 한 줄을 띄우고, 변경 이유를 `~한다`체의 짧은 문장으로 먼저 설명합니다.
  변경 전의 문제와 발생 조건, 선택한 방법의 근거를 인과가 드러나게 적습니다.
- 검토하고 택하지 않은 대안이 있으면 그 이유도 적습니다.
- 부수 변경, 제약, 의도적으로 남긴 한계처럼 서로 독립적인 사실은
  이유 아래에 글머리 기호(`- `) 목록으로 적습니다.
  나열할 사실이 없으면 목록을 생략합니다.
- diff에서 바로 알 수 있는 변경 내용은 되풀이하지 않습니다.
- 함수명, 설정 키, 오류 메시지는 검색할 수 있게 원문대로 적습니다.
- "리뷰 반영"이나 "위 문제 수정"처럼 다른 맥락이 있어야 이해되는 표현은 쓰지 않습니다.
- 값을 정한 근거가 실측 수치라면 그 수치를 남깁니다.
  수치가 없으면 다음 사람이 그 값을 되돌릴 근거도 함께 사라집니다.
- 한 줄은 72칼럼(한글은 글자당 2칼럼)을 넘지 않게 줄을 바꿉니다.
  목록 항목의 이어지는 줄은 2칸 들여씁니다.

```text
🐛 fix(config): 빈 설정 파일을 오류로 처리

설정 파일이 비어 있어도 모든 항목에 기본값을 적용해 실행했다. 저장이
중단되어 내용이 사라진 파일도 정상으로 처리되므로, 지정한 값이
무시된 사실을 알 수 없었다.

빈 파일을 읽으면 `config file is empty` 오류를 내고 종료한다. 경고만
출력하는 방식은 자동 실행에서 놓치기 쉬워 택하지 않았다.

- 설정 파일이 없을 때 기본값을 쓰는 동작은 유지
- 주석만 있는 파일도 빈 파일로 처리
```

#### Squash merge messages

이 레포는 squash 머지만 허용하므로([PR 규칙](#pull-request-guidelines)),
머지 커밋 본문은 각 커밋 본문을 이어붙인 것이 아니라 **다시 쓴 요약**입니다.
형식은 위 본문 규칙을 따르고, PR 전체의 변경 이유와 판단 근거를 정리합니다.
커밋 수는 본문이 길어져도 되는 근거가 아닙니다.

- 변경의 **축마다 핵심 판단**만 남깁니다.
  판단과 그 이유는 문장으로 설명하고 목록으로 쪼개지 않습니다.
- 구현 디테일(`how`)은 빼고 코드·docstring에 맡깁니다.
  파일 포맷·필드 수·내부 처리 순서 등이 여기 해당합니다.
- 범위에서 **제외한 것과 그 이유**는 남깁니다 —
  리뷰어가 PR 본문을 다시 열어보지 않아도 되게 합니다.

#### Plain language

**영어 용어를 직역하지 않습니다.** 그 분야 용어를 글자 그대로 옮기면
원문을 아는 사람만 읽힙니다. 우리말로 풀거나, 원어를 그대로 씁니다.

**은유와 구현 내부 용어를 쓰지 않습니다.** 코드 구조를 아는 사람만
읽히는 표현은 히스토리에 남을 문장으로 적절하지 않습니다.

| 쓰지 않음 | 대신 |
|-----------|------|
| 충족을 표면 가까운 단계로 눌러 배경으로 보냄 | 충족 칸을 배경색에 가깝게 칠함 |
| 기대치 0인 칸은 값이 아니라 키의 부재로 둠 | 기대치가 0인 달은 칸 자체를 만들지 않음 |
| 배치 성격의 읽기에 별도 인내심 | 리포트의 읽기는 락을 더 오래 기다림 |

#### Sentence endings

| 위치 | 어미 |
|------|------|
| 제목 | [제목 규칙](#commit-message-subject)의 명령조. 다체(`~한다`, `~했다`)로 쓰지 않음 |
| 이유를 설명하는 문장 | `~한다`체 |
| 목록 | 명사형 종결. 어색할 경우 음슴체(`~함`, `~음`)를 쓰되 한 메시지 안에서 섞지 않음 |

### Commit message footer

- 이슈 종료: `Closes #<번호>` / 이슈 참조: `Refs #<번호>`
- 동일 이슈에 `Closes`와 `Refs` 중복 금지
- 여러 이슈 참조: `Refs #17, #18`
- 키워드 뒤에 콜론을 붙이지 않음
- 여러 이슈: `Closes #17, #18` 또는 별도 라인

### Git hook installation

프로젝트의 개발 의존성을 설치하고 `pre-commit` 명령을 사용할 수 있게 준비합니다.
새로 클론한 저장소에서는 루트 디렉터리에서 아래 명령을 한 번 실행합니다.

```bash
pre-commit install
```

이 명령은 저장소 설정에 따라 `pre-commit`, `commit-msg`, `pre-push` 훅을 등록합니다.

### Pre-commit checks

수동으로 전체 파일을 검사하려면 저장소 루트에서 아래 명령을 실행합니다.

```bash
pre-commit run --all-files
```

pre-commit 훅은 ruff(check·format)·파일 위생 검사와 함께 `pytest`를 실행합니다.
커밋이 성립하려면 테스트가 모두 통과해야 하며, 이는 한 PR 안에서 테스트가 깨진 채로
커밋이 누적되는 것을 로컬에서 미리 차단합니다. (CI는 push된 브랜치 최종 상태를 별도로 검증합니다.)

## Documentation

### Line wrapping

작성물의 종류(surface)마다 렌더링·diff 특성이 달라 줄바꿈 기준을 다르게 적용합니다.

| Surface | 줄바꿈 | 근거 / 강제 수단 |
|---------|--------|------------------|
| 코드 | hard wrap | `ruff.toml`의 `line-length`가 SoT(현재 100). ruff가 강제 |
| 커밋 메시지 | hard wrap | [제목](#commit-message-subject) 50자·[본문](#commit-message-body) 72칼럼 |
| 마크다운 문서 | 한 문장 한 줄. 100칼럼은 문장이 길다는 신호 | 실제 개행으로 git diff·blame이 문장 단위로 떨어지게 함 (아래 세부 규칙) |
| Issue / PR 본문 | no wrap | GitHub 코멘트는 문단 내 단일 개행을 `<br>`로 렌더 |

#### Markdown wrapping details

- **한 문장을 한 줄로 둡니다.** 이것이 정책의 본체입니다.
  개행이 문장 경계에 맞으면 git diff·blame·머지 충돌이 문장 단위로 떨어집니다.
- **100칼럼은 접으라는 지시가 아니라 문장이 길다는 신호입니다.**
  줄이 100칼럼을 넘으면 먼저 **문장을 쪼갤 수 있는지** 봅니다 —
  대개 한 문장에 주장이 둘 들어 있어서 넘어갑니다.
  주장이 하나면 문장은 대체로 저절로 100칼럼 안에 들어옵니다.
- 쪼갤 수 없는 문장(긴 인용·링크·나열)만 주요 절 경계(쉼표·연결어미)에서 접습니다.
  짧은 문장을 억지로 더 쪼개지 않습니다.
- **칼럼은 표시폭으로 셉니다** — 한글·CJK 한 글자는 2칼럼이라 화면 폭이 기준입니다.
  바이트 수(`wc -c`)도 문자 수(`len`)도 기준이 아닙니다.
- 어절 하나가 그 자체로 100칼럼을 넘으면(긴 URL을 담은 링크) 접을 자리가 없으므로
  예외로 둡니다 — 억지로 쪼개면 구두점만 남은 줄이 생겨 더 나빠집니다.
- 소스(raw)에는 실제 개행이 들어가지만, GFM은 문단 내 단일 개행을 공백으로 렌더하므로
  GitHub에서는 줄바꿈 없이 흐르는 텍스트로 보입니다.
  따라서 `<br>`, 줄 끝 공백 2개, 줄 끝 백슬래시는 사용하지 않습니다.
- **반드시 어절(공백) 경계에서만 접습니다.**
  한글 단어 중간에서 접으면 렌더 시 공백이 끼어 단어가 깨집니다.
- 리스트·표·코드블록처럼 개행이 구조적 의미를 갖는 곳은 reflow하지 않습니다.

### Section headings

Markdown 문서의 제목과 섹션 제목은 짧은 영어 명사구로 쓰고, 본문은 한국어로 작성합니다.
한글 제목의 앵커는 브라우저에서 주소를 복사할 때 퍼센트 인코딩되어 읽을 수 없기 때문입니다.

- 첫 단어와 고유명사만 대문자로 시작합니다.
- 제목을 바꾸면 그 앵커를 가리키는 문서와 코드 주석의 링크도 함께 고칩니다.
- 개별 ADR과 조사·실측·릴리즈 기록은 작성 당시의 제목을 유지합니다.
  새 기록은 같은 종류의 기존 문서 형식을 따릅니다.

### Document layers and class names

클래스 rename이 문서 정합성을 깨지 않도록, 구체성이 사는 위치를 계층으로 고정합니다.

| 문서 | 성격 | 타입 이름 |
|------|------|-----------|
| `docs/adr/` | append-only 기록 | 역할·포트(계약)만. 구현 클래스명 금지 (세부: [adr/README.md](docs/adr/README.md)) |
| `docs/architecture.md` | 살아있는 문서 (상위) | 아키텍처 골격 타입(`BaseTransport`·`Panel`·`CategoryController`·`StateSynchronizer`)은 허용. 개수가 불어나는 어댑터는 역할 중심으로 서술 |
| `docs/sequences.md` · 코드 | 살아있는 문서 (하위) | **구현 클래스명·상호작용 시퀀스가 사는 곳.** rename 시 여기와 코드만 갱신 |

- **계약 표면 타입**(예: `BaseTransport` 인터페이스, HA MQTT Discovery·토픽 계약,
  `CategoryController`의 `apply_ha_command`/`apply_rs485_state` 표면)은 경계 계약 그 자체라
  상위 문서에 명시합니다. rename은 계약 변경이므로 문서 전체 갱신을 동반합니다.
- **아키텍처 골격 타입**(`Panel`·`StateSynchronizer` 등 시스템의 뼈대를 이루는 구조)도
  상위 문서가 명시합니다 — 이들을 빼면 아키텍처 서술 자체가 성립하지 않기 때문입니다.
- **개수가 불어나는 구현 어댑터**(transport 구현 `SerialTransport`·`SocketTransport`,
  데코레이터 `ReconnectingTransport`·`BusArbitrationTransport`, 기기별 leaf 빌더 등)는
  churn이 잦으므로 상위 문서에서는 역할("시리얼/소켓 transport", "재연결·버스중재 데코레이터",
  "기기 빌더")로 부르고, 구체 클래스명의 전체 인벤토리와 시퀀스는 하위 문서·코드가 소유합니다.

## Branches

### Branch naming

- 이슈가 있는 작업: `<type>/<issue-number>-<description>`
- 이슈 없이 진행하는 작업: `<type>/<description>`

- 타입은 커밋 메시지 타입과 일치 (`feat`, `fix`, `refactor`, `docs`, `chore` 등)
- description은 영어 소문자 + 하이픈 (kebab-case)
- 예시: `feat/12-add-boiler`, `fix/34-checksum-error`, `docs/45-update-readme`

#### Remote sync before branching

```bash
git fetch origin
git checkout main && git pull origin main
git checkout -b <branch-name>
```

## Pull Request

### Pull request guidelines

- [.github/pull_request_template.md](.github/pull_request_template.md) 양식 준수
- PR 제목 형식: `<emoji> <type>(<scope>): <subject>` — scope 필수
- `Related issues`에 종료할 이슈는 `Closes #N`, 일부 기여는 `Refs #N`으로 연결합니다.
- 종료하지 않는 관련 이슈도 `Refs #N`으로 적습니다.
- 연결할 이슈가 없으면 해당 절을 생략합니다. 같은 이슈에 `Closes`와 `Refs`를 중복하지 않습니다.

#### Issue and PR scope

이슈는 하나의 응집된 문제와 관찰 가능한 완료 조건을 다룹니다.
PR은 독립적으로 검토·병합할 수 있는 변경 단위로 구성합니다.
하나의 이슈를 하나의 PR로 완료하는 것을 기본으로 합니다.
리뷰 부담을 줄이거나 변경 순서를 명확히 하려면 여러 PR로 나눌 수 있습니다.
2~3개의 PR로 나눈다는 이유만으로 이슈를 분리하지 않습니다.

서로 독립적으로 완료할 수 있는 목표는 별도 이슈로 분리합니다.
하나의 PR에 관련 없는 여러 이슈를 묶지 않습니다.
PR 분할이 계속 늘어나면 이슈의 범위와 완료 조건을 다시 검토합니다.

부분 작업 PR은 `Refs #N`으로 연결합니다.
이슈의 남은 완료 조건을 충족하는 PR에서 `Closes #N`을 사용합니다.
그 PR을 병합할 때 다른 필수 PR도 병합되어 있어야 합니다.
이슈의 `Outcome`에는 전체 목표 달성 여부·관련 PR·남은 작업을 기록합니다.

#### PR titles

이 레포는 squash 머지만 허용하므로 **머지 커밋 제목 = PR 제목**입니다.
이슈 제목은 해결할 문제나 목표를, PR 제목은 해당 PR의 변경 내용을 요약합니다.
제목의 일치·불일치와 이슈·PR 개수는 CI 차단 조건으로 사용하지 않습니다.
PR 제목은 gitmoji·타입·scope·비어 있지 않은 변경 요약을 포함합니다.
`docs`와 `templates`는 변경 대상에 따라 선택하는 타입과 scope의 예시입니다.

```text
📝 docs(templates): 이슈·PR 템플릿 작성 기준 정리
🐛 fix(ci): PR 제목 검사 오류 수정
```

제목에는 `(#N)`을 쓰지 않습니다 — squash 머지 시 GitHub이 자동으로 붙입니다.

#### Automated title checks

`pr-title.yml` 워크플로가 [scripts/pr_title.py](scripts/pr_title.py)로 PR 제목을 점검합니다.
검사 입력은 PR 제목뿐입니다.
타입별 이모지와 제목 끝의 중복 번호를 보정하고, 남은 형식 위반은 CI 실패로 알립니다.
scope는 작성자가 변경 대상을 공백 없이 직접 적어야 합니다.

같은 저장소의 일반 PR은 제목을 자동 보정합니다.
외부 포크·Dependabot PR은 제목 수정 API를 호출하지 않고 필요한 수정을 안내합니다.

| 상황 | 처리 |
|------|------|
| gitmoji 누락 (`docs(templates): …`) | 타입에 대응하는 이모지를 자동 삽입 |
| 제목 끝 `(#N)` | 자동 제거 |
| scope 누락·공백 포함 | 실패 — 작성자가 변경 대상을 직접 명시 |
| 이모지와 타입 불일치 (`🐛 docs(templates): …`) | 실패 — 작성자가 이모지 또는 타입 수정 |
| 알 수 없는 타입·빈 변경 요약·잘못된 형식 | 실패 |

이모지-타입 매핑의 SoT는 commit-msg 훅이 쓰는 `cz-conventional-gitmoji` 테이블이며,
위 [타입 및 이모지 참조표](#types-and-emojis)가 그 테이블과 어긋나면 pytest가 실패합니다.

## Untracked file references

`.gitignore` 대상 파일(`.env` 등)은
커밋 메시지·PR 어디에도 언급하지 않습니다.

## Issues

### Duplicate issue check

새 이슈를 만들기 전에 관련 키워드로 기존 이슈를 검색해 중복 여부를
확인합니다.

```bash
gh issue list --search "<키워드>" --state all
```

번호가 이미 정해져 논의를 거친 이슈(사용자가 번호를 직접 지정한 경우)는
생략합니다.

### Issue template selection

| 템플릿 | 선택 기준 |
|--------|-----------|
| `feature` | 새로운 기능 추가 |
| `bug` | 버그 수정, 예상치 못한 동작 수정 |
| `refactor` | 외부 동작 변화 없는 코드 구조·설계 개선 |
| `chore` | 유지보수, 설정 변경, 의존성 업데이트, 문서 작업 |
| `spike` | 구현 전 조사·실험으로 판단 근거를 확보하는 작업 |

### Issue and PR templates

- 이슈·PR 본문의 섹션 제목과 구조 키워드는 영어로 유지합니다.
  설명과 안내 주석은 한국어로 작성합니다.
  `In`, `Out`, `Depends on`, `Blocks`, `Refs`, `Closes`를 유지합니다.
- 이슈의 `Background`, `Scope`, `Done when`에 문제·범위·관찰 가능한 완료 조건을 적습니다.
  `Done when`은 체크박스가 아닌 일반 리스트로 작성합니다.
  `Approach`와 `Tasks`는 필요할 때만 작성합니다.
  `Tasks`는 합의된 산출물의 큰 분할을 일반 리스트로 적고 `Scope`와 중복되면 생략합니다.
  실행 순서·커밋 계획·진행 상태는 이슈 본문이 아닌 Workpad의 `Plan`에 둡니다.
  예를 들어 `Tasks`는 ‘템플릿·정책 문서 정비’, `Plan`은 ‘기존 절차 이동 → 새 정책 추가 → 템플릿 변경’입니다.
  Workpad의 상세 운영은 [개발 워크플로우](docs/workflow.md#agent-workpad)를 따릅니다.
- `Starting points`에는 알고 있는 관련 경로와 이유를 적습니다.
  탐색은 해당 경로부터 시작하고 필요한 의존 관계를 따라 확장합니다.
  수정 파일을 확정하거나 탐색 범위를 제한하는 목록이 아니며 경로를 추측하지 않습니다.
- 이슈 본문에는 브랜치명을 적지 않습니다. 실제 브랜치는 PR에서 확인합니다.
- `Dependencies`는 관계가 있을 때만 작성하고 빈 항목은 삭제합니다.
  `Depends on`과 `Blocks`에는 착수·병합·운영 활성화 중 어느 단계의 조건인지 명시합니다.
- 일반 CI 검사 통과 여부와 테스트 개수를 고정 체크박스로 반복하지 않습니다.
  필수 검사 수행 의무는 유지하며 검사 도입·범위 변경이 목표이면 완료 조건에 포함합니다.
- PR의 `Test Plan`에는 핵심 검증 시나리오·실행 조건·관찰 결과와 근거를 적습니다.
  자동 테스트와 실제 연동·운영 확인을 구분합니다.
  미검증 범위와 완료 판단에 미치는 영향은 `Limitations and follow-up`에 적습니다.
- 이슈의 `Outcome`에는 목표 달성 여부·최종 결정·검증 요약·관련 PR을 기록합니다.
  남은 작업과 이슈 종료 가능 여부, PR 없이 끝난 작업의 결과와 근거도 포함합니다.
  기록·갱신 시점은 [개발 워크플로우](docs/workflow.md#outcome-and-closure)를 따릅니다.
  작은 작업은 결과 한 문장과 근거 링크로 충분하며 검증 상세는 PR·조사 기록에 연결합니다.
- `spike`는 조사 질문·방법·종료 기준과 확인한 사실·추정·미검증 범위를 구분합니다.
  채택·보류·기각도 유효한 결론이며 채택안 구현 성공을 조사 완료 조건으로 두지 않습니다.
  조사 범위를 벗어나는 구현은 범위를 합의하거나 후속 이슈로 분리합니다.

`spike`는 기존 `chore:` 제목과 `type:chore` 라벨을 사용합니다.

## Releases

릴리즈는 [릴리즈 절차](docs/release.md)를 따릅니다.
릴리즈 노트를 먼저 작성·검토하고 최종 검증 후 태그를 발행한 뒤,
GitHub 릴리즈와 HA 애드온 저장소의 버전·변경 내역을 갱신합니다.
