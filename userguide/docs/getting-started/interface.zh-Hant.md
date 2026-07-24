# 介面一覽

!!! info "機器翻譯"
    本翻譯由生成式 AI 模型生成，可能存在不準確之處。

本頁是一段導覽 Event Label Studio 視窗的教學。專案載入後，
螢幕會被分成幾個區域。先在這裡了解每個區域所在的位置，然後
依連結查看完整細節。

<figure markdown="span">
  ![載入錄製後的完整 Event Label Studio 視窗](../assets/06-project-3d.png){ .glb }
  <figcaption>開啟一段錄製後的整個視窗。下方各區域環繞著中央檢視排列。</figcaption>
</figure>

## 選單列

視窗最頂端是 **選單列（menu bar）**，包含 **檔案（File）**、**編輯（Edit）** 與
**設定（Settings）**。

<figure markdown="span">
  ![開啟的檔案選單](../assets/02-menu-file.png){ .glb }
  <figcaption><strong>檔案</strong> 選單：匯入、最近專案、匯出標籤等等。</figcaption>
</figure>

- **檔案（File）** — 匯入一段錄製、開啟 **最近專案（Recent Project）**、管理專案、關閉
  專案、匯出標籤，以及產生影片、截圖或列印。
- **編輯（Edit）** — **復原（Undo）**、**重做（Redo）**、**全選（Select All）**、**清除選取（Clear Selected）** 與 **範圍繪製（Paint
  Range）**。
- **設定（Settings）** — 開啟設定視窗（顯示、一般、專案管理、MCP、快速鍵
  與關於）。

<figure markdown="span">
  ![開啟的編輯選單](../assets/04-menu-edit.png){ .glb }
  <figcaption><strong>編輯</strong> 選單收納了各項編輯指令，每一項都附有鍵盤快速鍵。</figcaption>
</figure>

請參閱 [匯入錄製](../viewing/importing.md) 與
[設定參考](../settings/reference.md)。

## 工具列

選單列的正下方是 **工具列（toolbar）**。選取工具與檢視控制項
都位於這裡。

<figure markdown="span">
  ![3D 檢視中的工具列](../assets/08-toolbar.png){ .glb }
  <figcaption>3D 工具列：平移、框選、套索、魔棒、時間捲動、3D | XY 檢視切換，以及點大小滑桿。</figcaption>
</figure>

它收納了 **平移（Pan）**、**框選（Box）**、**套索（Lasso）** 與 **魔棒（Wand）** 選取工具、**時間
捲動（Time scroll）** 工具、**3D | XY** 檢視切換，以及 **點大小（Point size）** 滑桿。在 **XY**
檢視中，它還會顯示一個 **圈選（Circle）** 工具以及 **旋轉（Rotate）**、**上下翻轉（Flip Y）** 與 **左右翻轉（Flip X）**
按鈕。

請參閱 [選取工具](../labelling/selection.md) 與
[3D 與 XY 檢視](../viewing/views.md)。

## 左側面板

視窗左側是 **左側面板（left panel）**。它有三個區段。

<figure markdown="span">
  ![左側面板顯示資料集、統計與標籤](../assets/09-left-panel.png){ .glb }
  <figcaption>左側面板：<strong>資料集</strong>、<strong>統計</strong> 與 <strong>標籤</strong>。</figcaption>
</figure>

- **資料集（Dataset）** — 關於你所開啟錄製的資訊。
- **統計（Statistics）** — 事件的**總計（Total）**數量以及有多少是**未標註（Unlabelled）**的。
- **標籤（Labels）** — 建立類別、挑選作用中的標籤，並指定或清除標籤。

請參閱 [管理標籤](../labelling/labels.md)。

## 主檢視

中間的大片區域是 **主檢視（main view）**——也就是可互動的點雲。這
就是你旋轉、縮放與選取的地方。它會顯示 **3D** 點雲或平面的
**XY** 影像，取決於工具列上的檢視切換。

<figure markdown="span">
  ![帶有播放列的 XY 檢視](../assets/07-project-xy.png){ .glb }
  <figcaption>同一段錄製在平面的 <strong>XY</strong> 檢視中，下方帶有播放列。</figcaption>
</figure>

請參閱 [3D 與 XY 檢視](../viewing/views.md) 與
[顏色、點大小與面板](../viewing/display.md)。

## 右側面板

視窗右側是 **右側面板（right panel）**。

<figure markdown="span">
  ![右側面板顯示檢查器、標籤直方圖與範圍與過濾](../assets/10-right-panel.png){ .glb }
  <figcaption>右側面板：<strong>檢查器</strong>、<strong>標籤直方圖</strong> 與 <strong>範圍與過濾</strong>。</figcaption>
</figure>

- **檢查器（Inspector）** — 關於目前選取或某個點的細節。
- **標籤直方圖（Label Histogram）** — 有多少事件帶有各個標籤。
- **範圍與過濾（Ranges & Filters）** — 依時間、位置或極性限制顯示哪些事件。

請參閱 [範圍與過濾](../labelling/filters.md)。

!!! tip "騰出更多空間"
    兩側面板都可以用面板邊緣上的小 **‹** 與 **›** 按鈕收合起來，
    讓主檢視有更多空間。請參閱
    [顏色、點大小與面板](../viewing/display.md)。

## 播放列

在 **XY** 檢視中，主檢視底部會沿邊出現一條 **播放列（playback bar）**。

<figure markdown="span">
  ![XY 檢視中的播放列](../assets/19-playback-bar.png){ .glb }
  <figcaption>播放列：播放／暫停、逐格控制、速度與時間視窗。</figcaption>
</figure>

用它可以讓錄製沿時間向前播放、逐影格步進，並設定播放
速度與視窗。請參閱 [在時間中移動](../viewing/time.md)。

## 狀態列

視窗最底部是 **狀態列（status bar）**。

<figure markdown="span">
  ![狀態列的特寫](../assets/21-status-bar.png){ .glb }
  <figcaption>狀態列顯示即時資訊，包括正在使用的顯示卡。</figcaption>
</figure>

它會顯示實際正在使用的顯示卡，以及其他即時訊息。在
最左側，當可選的 AI 助理設定好時，會出現一個 **MCP** 狀態片。

---

接下來：[匯入錄製](../viewing/importing.md)。
