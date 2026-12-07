# Minetest와 함께하는 파이썬 프로그래밍

마인테스트(Minetest)에서 파이썬으로 놀아 보는 예제 모음입니다.
[`miney`](https://github.com/miney-py/miney)는 실행 중인 Minetest 서버에 접속해서 플레이어, 블록, 채팅, 인벤토리를 파이썬 코드로 다룰 수 있게 해 주는 라이브러리입니다.

- 강의 자료 : `Minetest와 함께하는 프로그래밍 입문.pptx`
- 한국어 번역 : `ko.zip`
- 예제 코드 : `1.connect_miney.py` ~ `11.set_node.py`

## 준비물

### 1. miney 배포판 내려받기

Minetest, mineysocket 모드, 파이썬, miney가 한 번에 들어 있는 압축 파일입니다.

<https://github.com/miney-py/miney_distribution/releases>

압축을 풀고 실행 파일(런처)을 실행하면 바로 시작할 수 있습니다.

### 2. miney 설치

이미 파이썬과 Minetest가 설치되어 있다면 pip으로 설치합니다.

```
pip install miney
```

### 3. minetest.conf 설정

miney는 Minetest 안에 설치된 `mineysocket` 모드를 통해 게임과 통신합니다.
`minetest.conf`에 아래 설정이 있어야 합니다.

```
secure.trusted_mods = mineysocket
```

이 저장소의 `minetest.conf`는 그 설정이 들어 있는 예시 파일입니다. 사용하는 Minetest의 `minetest.conf`에 같은 줄을 넣으면 됩니다.

### 4. 한국어 번역 (ko.zip)

`ko.zip`의 압축을 풀면 `ko/LC_MESSAGES/minetest.mo`가 나옵니다.
`ko` 폴더를 Minetest 설치 폴더의 `locale` 폴더 안에 넣고, Minetest의 설정(Settings)에서 언어를 한국어로 바꾸면 메뉴가 한국어로 표시됩니다.

## 실행 방법

1. Minetest를 실행하고 `Miney` 월드에 접속합니다.
   (`minetest.conf`의 `name = MineyPlayer` — 예제 코드는 `MineyPlayer`라는 이름으로 접속한 상태를 기준으로 합니다.)
2. 예제 파일을 파이썬으로 실행합니다.

   ```
   python 1.connect_miney.py
   ```

3. 게임 화면에서 결과를 확인합니다.

모든 예제는 `mt = miney.Minetest()`로 서버에 접속하는 것으로 시작합니다. 그래서 Minetest가 꺼져 있거나 접속한 플레이어가 없으면 오류가 납니다.

> **버전 안내**
> miney는 계속 개발 중인 라이브러리입니다. 이 저장소의 예제는 miney 배포판에 들어 있는 **miney 0.2.x API**를 기준으로 합니다.
> miney 0.5부터는 `mineysocket` 모드 대신 게임 프로토콜로 직접 통신하고 API도 바뀌었습니다. 최신 버전의 사용법은 [miney 문서](https://miney.readthedocs.io)를 참고하세요.

## 예제 파일

| 파일 | 설명 |
| --- | --- |
| `1.connect_miney.py` | Minetest에 접속하기 (모든 예제의 첫 단계) |
| `2.time_of_day.py` | 게임 안의 시간 바꾸기 (0.0 자정 ~ 0.5 정오 ~ 1.0 다음 날 자정) |
| `3.set_speed.py` | 플레이어의 이동 속도 바꾸기 |
| `4.chat_function.py` | 전체 채팅 보내기, 접속한 플레이어 목록 출력 |
| `4-1.chat_function2.py` | 메뉴와 입력을 이용한 채팅 (함수, while, if 연습) |
| `5.list_player.py` | 접속한 플레이어 목록 출력 |
| `6.list_tool.py` | 사용 가능한 도구(tool) 목록 출력 |
| `7.add_item.py` | 플레이어 인벤토리에 아이템 넣기 / 빼기 |
| `8.fly.py` | 비행(fly) 권한과 이동 속도 |
| `9.gravity.py` | 중력(gravity) 바꾸기 |
| `9-1.hp_event.py` | 체력(hp) 바꾸기 (체력 변화 이벤트는 주석으로 설명) |
| `10.pos.py` | 플레이어의 좌표(x, y, z) 읽고 옮기기 |
| `11.set_node.py` | 좌표에 블록 놓기 |

## 참고

- miney 문서 : <https://miney.readthedocs.io>
- 좌표 : x는 동(+) / 서(-), y는 위(+) / 아래(-), z는 남(+) / 북(-)입니다.
- 여러 예제에서 `mt.player.MineyPlayer`를 사용합니다. `MineyPlayer`는 `minetest.conf`의 `name`에 정한 이름이고, 다른 이름으로 접속했다면 `mt.player["내이름"]` 또는 `mt.player[0]`(첫 번째 접속자)으로 바꾸면 됩니다.
