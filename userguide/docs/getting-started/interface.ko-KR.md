# 한눈에 보는 인터페이스

!!! info "기계 번역"
    이 번역은 AI 언어 모델로 생성되었으며 부정확한 내용이 포함될 수 있습니다.

이 페이지는 Event Label Studio 창을 안내하는 둘러보기입니다. 프로젝트를 불러오면
화면이 몇 개의 영역으로 나뉩니다. 여기서 각 영역이 어디에 있는지 익힌 다음,
자세한 내용은 링크를 따라가세요.

<figure markdown="span">
  ![녹화를 불러온 Event Label Studio 창 전체](../assets/06-project-3d.png){ .glb }
  <figcaption>녹화가 열려 있는 창 전체. 아래 영역들은 중앙 뷰 주위에 배치되어 있습니다.</figcaption>
</figure>

## 메뉴 바

창 맨 위에는 **File**, **Edit**, **Settings**가 있는 **메뉴 바**가 있습니다.

<figure markdown="span">
  ![열려 있는 File 메뉴](../assets/02-menu-file.png){ .glb }
  <figcaption><strong>File</strong> 메뉴: Import, Recent Projects, Export Labels 등.</figcaption>
</figure>

- **File** — 녹화 가져오기, **Recent Project**(최근 프로젝트) 열기, 프로젝트
  관리, 프로젝트 닫기, 레이블 내보내기, 그리고 비디오, 스크린샷, 인쇄 만들기.
- **Edit** — **Undo**(실행 취소), **Redo**(다시 실행), **Select All**(모두
  선택), **Clear Selected**(선택 지우기), **Paint Range**(범위 칠하기).
- **Settings** — 설정 창을 엽니다(Display, General, Projects, MCP, Shortcuts,
  About).

<figure markdown="span">
  ![열려 있는 Edit 메뉴](../assets/04-menu-edit.png){ .glb }
  <figcaption><strong>Edit</strong> 메뉴에는 편집 명령이 있으며, 각각 키보드 단축키가 있습니다.</figcaption>
</figure>

[녹화 가져오기](../viewing/importing.md)와 [설정 참고서](../settings/reference.md)를
참고하세요.

## 툴바

메뉴 바 바로 아래에는 **툴바**가 있습니다. 여기에 선택 도구와 뷰 컨트롤이
있습니다.

<figure markdown="span">
  ![3D 보기의 툴바](../assets/08-toolbar.png){ .glb }
  <figcaption>3D 툴바: Pan, Box, Lasso, Wand, Time scroll, 3D | XY 보기 전환, 포인트 크기 슬라이더.</figcaption>
</figure>

여기에는 **Pan**(이동), **Box**(박스), **Lasso**(올가미), **Wand**(완드) 선택
도구, **Time scroll** 도구, **3D | XY** 보기 전환, **Point size**(포인트 크기)
슬라이더가 있습니다. **XY** 보기에서는 **Circle**(원) 도구와 **Rotate**(회전),
**Flip Y**(Y 뒤집기), **Flip X**(X 뒤집기) 버튼도 표시됩니다.

[선택 도구](../labelling/selection.md)와 [3D 및 XY 보기](../viewing/views.md)를
참고하세요.

## 왼쪽 패널

왼쪽에는 **왼쪽 패널**이 있습니다. 세 개의 섹션으로 이루어져 있습니다.

<figure markdown="span">
  ![Dataset, Statistics, Labels를 보여주는 왼쪽 패널](../assets/09-left-panel.png){ .glb }
  <figcaption>왼쪽 패널: <strong>Dataset</strong>, <strong>Statistics</strong>, <strong>Labels</strong>.</figcaption>
</figure>

- **Dataset** — 열려 있는 녹화에 대한 정보.
- **Statistics** — 전체(**Total**) 이벤트 수와 **레이블 없음(Unlabelled)** 이벤트
  수.
- **Labels** — 클래스를 만들고, 활성 레이블을 고르고, 레이블을 할당하거나
  지웁니다.

[레이블 관리하기](../labelling/labels.md)를 참고하세요.

## 메인 뷰

가운데의 넓은 영역은 **메인 뷰**입니다 — 대화형 포인트 클라우드입니다. 여기서
회전, 확대/축소, 선택을 합니다. 툴바의 보기 전환에 따라 **3D** 구름 또는 평면
**XY** 이미지를 보여줍니다.

<figure markdown="span">
  ![재생 바가 있는 XY 보기](../assets/07-project-xy.png){ .glb }
  <figcaption>같은 녹화를 평면 <strong>XY</strong> 보기로 본 모습, 아래에 재생 바가 있습니다.</figcaption>
</figure>

[3D 및 XY 보기](../viewing/views.md)와
[색상, 포인트 크기 및 패널](../viewing/display.md)을 참고하세요.

## 오른쪽 패널

오른쪽에는 **오른쪽 패널**이 있습니다.

<figure markdown="span">
  ![Inspector, Label Histogram, Ranges & Filters를 보여주는 오른쪽 패널](../assets/10-right-panel.png){ .glb }
  <figcaption>오른쪽 패널: <strong>Inspector</strong>, <strong>Label Histogram</strong>, <strong>Ranges &amp; Filters</strong>.</figcaption>
</figure>

- **Inspector** — 현재 선택 영역이나 포인트에 대한 세부 정보.
- **Label Histogram** — 각 레이블이 몇 개의 이벤트를 가지고 있는지.
- **Ranges & Filters** — 시간, 위치 또는 극성(polarity)에 따라 어떤 이벤트를
  표시할지 제한합니다.

[범위 및 필터](../labelling/filters.md)를 참고하세요.

!!! tip "공간 넓히기"
    양쪽 사이드 패널은 패널 가장자리의 작은 **‹**와 **›** 버튼으로 접을 수
    있으며, 이렇게 하면 메인 뷰에 더 많은 공간이 생깁니다.
    [색상, 포인트 크기 및 패널](../viewing/display.md)을 참고하세요.

## 재생 바

**XY** 보기에서는 메인 뷰 하단을 따라 **재생 바**가 나타납니다.

<figure markdown="span">
  ![XY 보기의 재생 바](../assets/19-playback-bar.png){ .glb }
  <figcaption>재생 바: 재생/일시정지, 단계 컨트롤, 속도, 시간 윈도우.</figcaption>
</figure>

이를 사용해 녹화를 시간순으로 재생하고, 프레임별로 단계 이동하고, 재생 속도와
윈도우를 설정합니다. [시간 이동하기](../viewing/time.md)를 참고하세요.

## 상태 표시줄

창 맨 아래에는 **상태 표시줄**이 있습니다.

<figure markdown="span">
  ![상태 표시줄 확대 모습](../assets/21-status-bar.png){ .glb }
  <figcaption>상태 표시줄은 사용 중인 그래픽 카드를 포함한 실시간 정보를 보여줍니다.</figcaption>
</figure>

실제로 사용 중인 그래픽 카드와 기타 실시간 메시지를 표시합니다. 맨 왼쪽에는
선택적인 AI 어시스턴트가 설정되어 있을 때 **MCP** 상태 칩이 나타납니다.

---

다음: [녹화 가져오기](../viewing/importing.md).
