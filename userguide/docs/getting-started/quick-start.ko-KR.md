# 빠른 시작: 첫 레이블 만들기

!!! info "기계 번역"
    이 번역은 AI 언어 모델로 생성되었으며 부정확한 내용이 포함될 수 있습니다.

이 페이지는 완전히 처음 시작하는 상태에서 파일 저장까지, 첫 객체를 레이블링하는
과정을 약 **10분** 안에 안내합니다. 모든 단계를 순서대로 따라 하세요 — 아무것도
전제하지 않습니다.

끝에 이르면 녹화를 가져오고, 레이블을 만들고, 객체를 선택하고, 레이블을 할당하고,
결과를 내보내게 됩니다.

!!! note "시작하기 전에"
    앱이 [설치](installation.md)되고 [실행 중](launching.md)인지 확인하세요.
    브라우저의 **http://127.0.0.1:5173**에서 Event Label Studio가 열려 있어야
    합니다.

## 1단계 — 빈 화면에서 시작하기

프로젝트가 불러와지지 않은 상태로 앱이 열리면, 상단에 메뉴 바가 있는 거의 빈
창이 보입니다.

<figure markdown="span">
  ![프로젝트를 불러오기 전의 빈 Event Label Studio 창](../assets/01-landing-empty.png){ .glb }
  <figcaption>랜딩 화면. 모든 것은 <strong>File</strong> 메뉴에서 시작됩니다.</figcaption>
</figure>

## 2단계 — 녹화 가져오기

1. 메뉴 바에서 **File → Import…**을 클릭합니다. → 파일 선택기가 열립니다.
2. `.es` 녹화 중 하나를 선택하고 확인합니다. → **Name project** 대화 상자가
   나타납니다.
3. 이 프로젝트의 짧은 이름을 입력하세요. 예를 들어 `my-first-project`처럼 입력한
   뒤 확인합니다.

<figure markdown="span">
  ![프로젝트 이름을 묻는 Name project 대화 상자](../assets/05-name-project-dialog.png){ .glb }
  <figcaption><strong>Name project</strong> 대화 상자. 이 이름은 나중에 이 프로젝트를 찾는 방법이 됩니다.</figcaption>
</figure>

!!! tip "이름은 별도의 프로젝트를 만듭니다"
    **같은** 녹화를 **다른** 이름으로 가져오면 독립적인 프로젝트가 만들어집니다.
    이미 존재하는 이름을 입력하면 앱이 다음과 같이 알려줍니다:
    *"A project with this name already exists — it will be opened instead of
    re-imported."*

이제 앱이 녹화를 불러옵니다. *"Opening dataset"*, *"Loading points"*, *"Building
GPU buffers"* 같은 짧은 진행 메시지가 경과 시간과 함께 표시됩니다. 큰 녹화의
경우 잠시 걸릴 수 있습니다.

## 3단계 — 녹화를 3D로 살펴보기

불러오기가 끝나면, 녹화가 **3D 보기**에서 포인트 구름으로 나타납니다. 각 포인트는
하나의 이벤트이며, 수평 위치(x), 수직 위치(y), 시간(t)에 따라 배치됩니다.

<figure markdown="span">
  ![3D 보기에 불러온 녹화](../assets/06-project-3d.png){ .glb }
  <figcaption>3D 포인트 클라우드로 표시된 녹화. 한 축을 따라 시간이 흐르므로, 움직이는 객체는 줄무늬처럼 보입니다.</figcaption>
</figure>

구름을 둘러보려면:

- **회전(궤도):** 왼쪽 마우스 버튼을 누른 채 드래그합니다.
- **확대/축소:** 마우스 휠을 굴립니다.
- **이동(Pan):** 가운데 마우스 버튼으로 드래그합니다.

움직이는 객체를 골라낼 수 있을 때까지 구름을 회전시키세요 — 보통 대각선 방향의
줄무늬처럼 보입니다.

## 4단계 — 레이블 만들기

새 프로젝트는 **레이블이 없는** 상태로 시작하므로, 첫 번째 레이블을 직접
만듭니다.

1. **왼쪽 패널**을 보세요. 아래쪽 근처의 **Labels** 섹션을 찾습니다.
2. **New label…** 상자를 클릭하고 `Vehicle` 같은 클래스 이름을 입력한 다음
   ++enter++를 누릅니다. → "Vehicle"이라는 이름의 색이 있는 칩이 목록에
   나타납니다.

<figure markdown="span">
  ![새 Vehicle 레이블을 보여주는 왼쪽 패널](../assets/15-labels-panel.png){ .glb }
  <figcaption>"Vehicle" 레이블을 만든 후의 왼쪽 패널. 색상은 자동으로 지정됩니다.</figcaption>
</figure>

방금 만든 레이블은 이제 **활성** 레이블입니다 — 선택 영역을 할당할 때 적용되는
레이블입니다.

## 5단계 — 객체 선택하기

1. **툴바**에서 **Box**(박스) 도구를 클릭하거나 ++b++를 누릅니다.
2. 3단계에서 찾은 객체 주위에 사각형을 드래그합니다. → 안에 있는 포인트들이 선택
   강조 색으로 바뀝니다.

<figure markdown="span">
  ![3D 구름의 일부 위에 그려진 박스 선택](../assets/12-box-selection.png){ .glb }
  <figcaption>박스 선택. 사각형 안에 있는 포인트만 선택됩니다.</figcaption>
</figure>

!!! tip "일부 포인트를 놓쳤나요?"
    ++shift++를 누른 채 다시 드래그하면 선택에 포인트를 **추가**합니다.
    ++ctrl++를 누른 채 드래그하면 포인트를 **제거**합니다. 그냥 드래그하면 선택이
    교체됩니다.

## 6단계 — 레이블 할당하기

객체를 선택한 상태에서 "Vehicle" 레이블을 지정합니다:

- ++enter++를 누르거나, **또는**
- **Labels** 섹션의 **Assign Selected** 버튼을 클릭합니다.

→ 선택된 포인트들이 레이블의 색상을 띱니다. 방금 첫 번째 객체를 레이블링했습니다.

## 7단계 — Label Histogram 확인하기

**오른쪽 패널**을 열고 **Label Histogram**을 보세요. 이제 각 레이블이 몇 개의
이벤트를 가지고 있는지 보여줍니다.

<figure markdown="span">
  ![Vehicle 레이블의 개수를 보여주는 Label Histogram](../assets/15b-label-histogram.png){ .glb }
  <figcaption>Label Histogram. 각 막대는 해당 레이블에 할당된 이벤트 수를 셉니다.</figcaption>
</figure>

왼쪽 패널의 **Statistics** 섹션도 업데이트되어, 전체(**Total**) 이벤트 수와 아직
**레이블 없음(Unlabelled)**인 이벤트 수를 보여줍니다.

## 8단계 — 실수했나요? 실행 취소

잘못된 포인트를 레이블링했다면 ++ctrl+z++를 눌러 **실행 취소**합니다. 다시 누르면
더 뒤로 되돌아갑니다. 다시 실행하려면 ++ctrl+y++를 누르세요. 모든 레이블링
작업은 취소할 수 있으니, 마음껏 시험해 보세요.

## 9단계 — 레이블 내보내기

만족스러우면 레이블을 파일로 내보냅니다. (레이블링은 작업하는 동안 프로젝트에
자동으로 보관되며, 내보내기는 다른 곳에서 사용할 파일을 생성합니다.)

1. **File → Export Labels…**을 클릭합니다. → 내보내기 대화 상자가 열립니다.
2. 원하는 형식을 체크합니다: **.npz (labels)**, **.ply (point cloud)** 또는
   **.csv (table)**.
3. 내보내기를 확인합니다.

!!! note "키보드 단축키에 대하여"
    메뉴에는 **Export Labels…** 옆에 ++ctrl+e++가 표시되지만, 이 단축키는 이
    빌드에서 활성화되어 있지 않습니다. 항상 메뉴에서 **File → Export Labels…**을
    사용하세요.

이것이 전체 흐름입니다: **가져오기 → 레이블링 → 내보내기**. 축하합니다!

## 다음으로 갈 곳

<div class="grid cards" markdown>

-   :material-view-dashboard-outline: __화면 익히기__

    창의 모든 부분을 안내하는 둘러보기.
    [한눈에 보는 인터페이스](interface.md)를 참고하세요.

-   :material-cursor-default-click: __더 많은 선택 방법__

    박스, 원, 올가미 도구와 추가/빼기 보조 기능.
    [선택 도구](../labelling/selection.md)를 참고하세요.

-   :material-tag-multiple: __여러 레이블로 작업하기__

    클래스를 만들고, 전환하고, 관리합니다.
    [레이블 관리하기](../labelling/labels.md)를 참고하세요.

-   :material-auto-fix: __클릭 한 번으로 객체 전체 레이블링하기__

    완드는 한 지점에서 시작해 선택 영역을 키웁니다.
    [완드](../labelling/wand.md)를 참고하세요.

</div>
