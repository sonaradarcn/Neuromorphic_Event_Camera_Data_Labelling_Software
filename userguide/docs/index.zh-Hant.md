# Event Label Studio — 使用者指南

!!! info "機器翻譯"
    本翻譯由生成式 AI 模型生成，可能存在不準確之處。

歡迎！**Event Label Studio**（ELS）是一款用於**標註事件相機錄製**的
工具。它會把錄製內容顯示為一個可互動的三維點雲，讓你可以旋轉、選取
與繪製，藉此為錄製中的每一個事件賦予標籤——例如
「汽車」、「行人」或「雜訊」。

本指南是為**從未使用過本軟體**的人撰寫的。每一項
工作都被拆成小的編號步驟，而且大多數畫面都附有圖片。你
不需要任何程式設計知識就能照著操作。

<figure markdown="span">
  ![Event Label Studio 在 3D 檢視中顯示一段錄製](assets/06-project-3d.png){ .glb }
  <figcaption>Event Label Studio 已在 3D 檢視中載入一段錄製。</figcaption>
</figure>

## 三段動畫，快速看懂原理

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="動畫：神經形態相機是什麼" loading="lazy"></iframe>
  <figcaption>普通相機按時鐘把整塊感測器整片讀出。神經形態相機不是這樣：每個像素各自盯著自己的亮度，只在亮度發生變化時才回報，各報各的，精確到微秒。</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="動畫：為什麼需要時間軸" loading="lazy"></iframe>
  <figcaption>把錄製檔壓平成一張圖，兩個物體會混在一起；給事件加上它們原本的時間軸，兩者就落到了不同的層上。</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="動畫：一次完整的標註流程" loading="lazy"></iframe>
  <figcaption>一次標註從頭到尾：匯入錄製檔、定義類別、篩選、選擇標註方式、檢查、匯出。</figcaption>
</figure>

三段動畫都會自動循環播放。點擊可暫停或繼續。

## 你可以用它做什麼？

<div class="grid cards" markdown>

-   :material-cursor-default-click: __手動選取並標註事件__

    在成群的事件周圍畫出框選、圈選或套索形狀，並將它們指定給某個
    標籤。請參閱 [選取工具](labelling/selection.md)。

-   :material-auto-fix: __一鍵標註整個物體__

    **魔棒**會從單一點擊開始擴展選取，直到涵蓋整個移動的
    物體。請參閱 [魔棒](labelling/wand.md)。

-   :material-motion-play: __跨時間追蹤一個物體__

    **傳播追蹤**會在整段錄製中追蹤某個物體，讓你不必
    在每一影格重新選取它。請參閱 [傳播追蹤](labelling/tracking.md)。

-   :material-robot-happy: __讓 AI 助理幫忙__

    可選的 **AI 模式**會從你已經做好的標籤中學習，並替你標註
    其餘部分。請參閱 [AI 模式的功能](ai/overview.md)。

-   :material-export: __匯出以供機器學習使用__

    將你的標籤儲存為 `.npz`、`.ply` 或 `.csv`，即可用於訓練模型。請參閱
    [匯出標籤與資料](projects/export.md)。

</div>

## 初次使用？從這些開始

1. [需求與安裝](getting-started/installation.md) — 你需要什麼以及
   如何設定。
2. [啟動應用程式](getting-started/launching.md) — 如何啟動本軟體。
3. [快速入門：你的第一批標籤](getting-started/quick-start.md) — 在大約十分鐘內標註你的第一個
   物體。
4. [介面一覽](getting-started/interface.md) — 導覽螢幕上的每一個部分。

!!! tip "如何閱讀本指南"
    各頁面依主題分組列在頁面頂端（**Getting started**、**Viewing
    data**、**Labelling** 等等）。在每個分組內，第一次請依
    順序逐頁閱讀。之後你可以透過頂端的搜尋框直接跳到你需要的功能。

!!! note "關於用詞的說明"
    任何你會點擊的項目都以**粗體**呈現，例如 **File → Import…**。你
    按下的按鍵會像 ++ctrl+z++ 這樣顯示。螢幕上的確切文字則以「引號」
    呈現。
