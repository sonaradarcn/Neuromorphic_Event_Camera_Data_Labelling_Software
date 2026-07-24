# 요구 사항 및 설치

!!! info "기계 번역"
    이 번역은 AI 언어 모델로 생성되었으며 부정확한 내용이 포함될 수 있습니다.

이 페이지는 컴퓨터에 무엇이 필요한지, 그리고 Event Label Studio를 처음 설치하는
방법을 설명합니다. 이 작업은 한 번만 하면 됩니다.

## 필요한 것

| 항목 | 세부 사항 |
| --- | --- |
| **운영 체제** | Windows, macOS 또는 Linux. Windows에는 원클릭 실행기가 있으며, 다른 시스템에서는 두 개의 명령으로 앱을 시작합니다. |
| **웹 브라우저** | Google Chrome을 권장합니다. 앱은 브라우저 안에서 실행됩니다. |
| **Python 3.10** | *conda* 환경을 통해 설치됩니다(아래에서 설명). |
| **Node.js 18 이상** | 브라우저에서 보게 되는 앱 부분을 실행하는 데 필요합니다. |
| **녹화 파일** | `.es` 형식의 이벤트 카메라 녹화 하나 이상. |

!!! info "conda란 무엇인가요?"
    *Conda*는 컴퓨터의 다른 부분을 건드리지 않고 Python과 소프트웨어에 필요한
    모든 추가 구성 요소를 설치해 주는 무료 도구입니다. 없다면 먼저 공식
    웹사이트에서 **Miniconda**를 설치하세요.

## 1단계 — 소프트웨어 다운로드

GitHub에서 프로젝트를 다운로드하거나 복제합니다:

```bash
git clone https://github.com/sonaradarcn/Event-Label-Studio.git
cd Event-Label-Studio
```

`.zip` 파일을 받았다면 압축을 풀고 생성된 폴더를 터미널에서 여세요.

## 2단계 — Python 환경 생성

프로젝트 폴더 안에서 다음을 실행합니다:

```bash
conda env create -f environment.yml
conda activate eventcamera-blender
```

첫 번째 명령은 포함된 `environment.yml` 파일을 읽어 Python 3.10과 백엔드에
필요한 모든 패키지(Flask, NumPy, SciPy 등)를 함께 설치합니다. 몇 분 정도 걸릴 수
있습니다. 두 번째 명령은 터미널을 새로운 환경으로 전환하는데, 이 환경의 이름은
이제 **eventcamera-blender**입니다.

## 3단계 — 브라우저 부분 설치

```bash
cd prototype/frontend
npm install
cd ../..
```

이는 인터페이스에 사용되는 패키지를 다운로드합니다. 이 작업도 한 번만 하면
됩니다.

## 4단계(선택) — AI 어시스턴트 활성화

AI 지원 레이블링 모드에는 `environment.yml`에 **포함되지 않은** 두 개의 추가
Python 패키지가 필요합니다:

```bash
pip install pillow "mcp[cli]"
```

지금은 건너뛰고 나중에 AI 모드를 사용해 보기로 결정했을 때 해도 됩니다. AI 설정의
나머지는 [설정하기](../ai/setup.md)를 참고하세요.

## 5단계 — 녹화 파일 추가

`.es` 녹화 파일을 프로젝트 안의 다음 폴더에 넣으세요:

```
event_camera_get_started/recordings/
```

그러면 앱에서 녹화를 가져올 때 해당 파일들이 나타납니다.

---

설치가 완료되었습니다. 다음: [앱 실행하기](launching.md).

!!! warning "비밀번호 보호 없음"
    Event Label Studio에는 로그인이나 비밀번호가 없습니다. 본인의 컴퓨터나 신뢰할
    수 있는 네트워크에서만 실행하세요. 다른 컴퓨터에서 접근해야 한다면 [앱
    실행하기](launching.md#running-on-a-remote-server)에 설명된 SSH 터널 방식을
    사용하세요.
