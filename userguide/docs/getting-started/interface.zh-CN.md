# 界面速览

本页带你游览 Event Label Studio 窗口。一旦加载了工程，界面就会被划分为若干区域。先在这里了解每个区域的位置，然后跟随链接查看完整细节。

<figure markdown="span">
  ![加载了录制文件的完整 Event Label Studio 窗口](../assets/06-project-3d.png){ .glb }
  <figcaption>打开了一段录制文件的整个窗口。下面介绍的各区域都环绕在中央视图的四周。</figcaption>
</figure>

## 菜单栏

窗口最顶端是**菜单栏**，包含 **File**、**Edit** 和 **Settings**。

<figure markdown="span">
  ![打开的 File 菜单](../assets/02-menu-file.png){ .glb }
  <figcaption><strong>File</strong> 菜单：Import、Recent Projects、Export Labels 等。</figcaption>
</figure>

- **File** — 导入录制文件、打开**最近工程 (Recent Project)**、管理工程、关闭项目、导出标签，以及生成视频、截图或打印。
- **Edit** — **Undo**、**Redo**、**Select All**、**Clear Selected** 和 **Paint Range**。
- **Settings** — 打开设置窗口（Display、General、Projects、MCP、Shortcuts 和 About）。

<figure markdown="span">
  ![打开的 Edit 菜单](../assets/04-menu-edit.png){ .glb }
  <figcaption><strong>Edit</strong> 菜单收纳了编辑命令，每条都带有一个键盘快捷键。</figcaption>
</figure>

参见 [导入录制文件](../viewing/importing.md) 和 [设置参考](../settings/reference.md)。

## 工具栏

菜单栏正下方是**工具栏**。选择工具和视图控制都在这里。

<figure markdown="span">
  ![3D 视图中的工具栏](../assets/08-toolbar.png){ .glb }
  <figcaption>3D 工具栏：Pan、Box、Lasso、Wand、Time scroll、3D | XY 视图切换以及点大小滑块。</figcaption>
</figure>

它包含 **Pan**、**Box**、**Lasso** 和 **Wand** 选择工具、**Time scroll** 工具、**3D | XY** 视图切换以及 **Point size** 滑块。在 **XY** 视图中，它还会显示一个 **Circle** 工具以及 **Rotate**、**Flip Y** 和 **Flip X** 按钮。

参见 [选择工具](../labelling/selection.md) 和 [3D 与 XY 视图](../viewing/views.md)。

## 左侧面板

窗口左侧是**左侧面板**。它有三个部分。

<figure markdown="span">
  ![显示 Dataset、Statistics 和 Labels 的左侧面板](../assets/09-left-panel.png){ .glb }
  <figcaption>左侧面板：<strong>Dataset</strong>、<strong>Statistics</strong> 和 <strong>Labels</strong>。</figcaption>
</figure>

- **Dataset** — 关于你所打开录制文件的信息。
- **Statistics** — 事件的**总计 (Total)** 数量以及有多少是**未标注 (Unlabelled)** 的。
- **Labels** — 创建类别、选取当前活动标签，以及分配或清除标签。

参见 [管理标签](../labelling/labels.md)。

## 主视图

中间的大块区域是**主视图**——可交互的点云。你在这里旋转、缩放和选择。它会显示 **3D** 点云或平面 **XY** 图像，具体取决于工具栏上的视图切换。

<figure markdown="span">
  ![带播放条的 XY 视图](../assets/07-project-xy.png){ .glb }
  <figcaption>同一段录制文件在平面 <strong>XY</strong> 视图中的样子，下方是播放条。</figcaption>
</figure>

参见 [3D 与 XY 视图](../viewing/views.md) 和 [颜色、点大小与面板](../viewing/display.md)。

## 右侧面板

窗口右侧是**右侧面板**。

<figure markdown="span">
  ![显示 Inspector、Label Histogram 和 Ranges & Filters 的右侧面板](../assets/10-right-panel.png){ .glb }
  <figcaption>右侧面板：<strong>Inspector</strong>、<strong>Label Histogram</strong> 和 <strong>Ranges &amp; Filters</strong>。</figcaption>
</figure>

- **Inspector** — 关于当前选区或某个点的详细信息。
- **Label Histogram** — 每个标签各带有多少个事件。
- **Ranges & Filters** — 按时间、位置或极性限制显示哪些事件。

参见 [范围与过滤](../labelling/filters.md)。

!!! tip "腾出更多空间"
    两侧面板都可以用面板边缘上的小 **‹** 和 **›** 按钮折叠收起，从而给主视图更多空间。参见 [颜色、点大小与面板](../viewing/display.md)。

## 播放条

在 **XY** 视图中，主视图底部会出现一条**播放条**。

<figure markdown="span">
  ![XY 视图中的播放条](../assets/19-playback-bar.png){ .glb }
  <figcaption>播放条：播放/暂停、步进控制、速度以及帧窗口。</figcaption>
</figure>

用它可以让录制文件沿时间向前播放、逐帧步进，并设置播放速度和帧窗口。参见 [在时间中移动](../viewing/time.md)。

## 状态栏

窗口最底部是**状态栏**。

<figure markdown="span">
  ![状态栏的特写](../assets/21-status-bar.png){ .glb }
  <figcaption>状态栏显示实时信息，包括正在使用的显卡。</figcaption>
</figure>

它会显示实际正在使用的显卡以及其他实时信息。在最左侧，当可选的 AI 助手已设置好时，会出现一个 **MCP** 状态小标签。

---

下一步：[导入录制文件](../viewing/importing.md)。
