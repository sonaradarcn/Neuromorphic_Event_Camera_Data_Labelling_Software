# Event Label Studio — 사용자 가이드

!!! info "기계 번역"
    이 번역은 AI 언어 모델로 생성되었으며 부정확한 내용이 포함될 수 있습니다.

환영합니다! **Event Label Studio**(ELS)는 **이벤트 카메라 녹화를 레이블링**하기
위한 도구입니다. 녹화 내용을 회전, 선택, 칠하기가 가능한 대화형 3차원 포인트
클라우드로 보여줌으로써, 녹화의 모든 이벤트에 예를 들어 "자동차", "보행자",
"노이즈" 같은 레이블을 지정할 수 있게 해줍니다.

이 가이드는 **이 소프트웨어를 한 번도 사용해 본 적이 없는 분들**을 위해
작성되었습니다. 모든 작업은 번호가 매겨진 작은 단계로 나뉘어 있으며, 대부분의
화면은 그림으로 보여집니다. 이 가이드를 따라 하는 데 프로그래밍 지식은 전혀
필요하지 않습니다.

<figure markdown="span">
  ![3D 보기에서 녹화를 보여주는 Event Label Studio](assets/06-project-3d.png){ .glb }
  <figcaption>3D 보기에 녹화를 불러온 Event Label Studio.</figcaption>
</figure>

## 세 개의 애니메이션으로 보는 원리

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="애니메이션: 뉴로모픽 카메라란 무엇인가" loading="lazy"></iframe>
  <figcaption>일반 카메라는 클록에 맞춰 센서 전체를 한 번에 읽어냅니다. 뉴로모픽 카메라는 다릅니다. 각 픽셀이 자신의 밝기를 스스로 지켜보다가, 그 밝기가 변할 때만 마이크로초 단위로 각자 보고합니다.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="애니메이션: 시간축이 필요한 이유" loading="lazy"></iframe>
  <figcaption>녹화를 한 장의 이미지로 눌러 담으면 두 물체가 섞이지만, 이벤트에 본래의 시간축을 주면 서로 다른 층으로 분리됩니다.</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="애니메이션: 라벨링 작업의 처음부터 끝까지" loading="lazy"></iframe>
  <figcaption>라벨링 한 세션의 전 과정: 녹화 불러오기, 클래스 정의, 필터, 라벨링 방식 선택, 검토, 내보내기.</figcaption>
</figure>

세 애니메이션 모두 자동으로 재생되며 반복됩니다. 클릭하면 일시정지하거나 다시 재생할 수 있습니다.

## 이 도구로 무엇을 할 수 있나요?

<div class="grid cards" markdown>

-   :material-cursor-default-click: __이벤트를 직접 선택하고 레이블링하기__

    이벤트 그룹 주위에 박스, 원 또는 올가미 모양을 그려서 레이블에 할당합니다.
    [선택 도구](labelling/selection.md)를 참고하세요.

-   :material-auto-fix: __클릭 한 번으로 객체 전체 레이블링하기__

    **완드(magic wand)**는 한 번의 클릭에서 시작해 움직이는 객체 전체를 덮도록
    선택 영역을 키웁니다. [완드](labelling/wand.md)를 참고하세요.

-   :material-motion-play: __시간에 따라 객체를 따라가기__

    **트랙 전파(Propagation tracking)**는 녹화 전체에 걸쳐 객체를 따라가므로,
    모든 프레임에서 다시 선택할 필요가 없습니다.
    [트랙 전파](labelling/tracking.md)를 참고하세요.

-   :material-robot-happy: __AI 어시스턴트의 도움 받기__

    선택적인 **AI 모드**는 이미 만든 레이블에서 학습하여 나머지를 대신
    레이블링해 줍니다. [AI 모드가 하는 일](ai/overview.md)을 참고하세요.

-   :material-export: __머신러닝을 위해 내보내기__

    레이블을 `.npz`, `.ply` 또는 `.csv`로 저장하여 모델 학습에 바로 사용할 수
    있습니다. [레이블 및 데이터 내보내기](projects/export.md)를 참고하세요.

</div>

## 처음이신가요? 여기서 시작하세요

1. [요구 사항 및 설치](getting-started/installation.md) — 필요한 것과 설정
   방법.
2. [앱 실행하기](getting-started/launching.md) — 소프트웨어를 시작하는 방법.
3. [빠른 시작: 첫 레이블 만들기](getting-started/quick-start.md) — 약 10분 안에
   첫 객체를 레이블링합니다.
4. [한눈에 보는 인터페이스](getting-started/interface.md) — 화면의 모든 부분을
   둘러봅니다.

!!! tip "이 가이드를 읽는 방법"
    페이지는 화면 상단을 따라 그룹으로 묶여 있습니다(**시작하기**, **데이터
    보기**, **레이블링** 등). 처음에는 각 그룹 안의 페이지를 순서대로
    진행하세요. 이후에는 상단의 검색 상자를 사용해 필요한 기능으로 바로 이동할
    수 있습니다.

!!! note "표기에 대한 안내"
    클릭하는 모든 것은 **굵게** 표시됩니다. 예를 들어 **File → Import…**과
    같습니다. 누르는 키는 ++ctrl+z++처럼 표시됩니다. 화면에 나타나는 정확한
    텍스트는 "따옴표"로 표기됩니다.
