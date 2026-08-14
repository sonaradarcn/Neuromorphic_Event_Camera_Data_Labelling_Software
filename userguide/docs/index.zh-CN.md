# Event Label Studio — 用户指南

欢迎！**Event Label Studio**（ELS）是一款用于**标注事件相机录制文件**的工具。它把录制文件（recording）显示为一个可交互的三维点云（point cloud），你可以旋转、选择和绘制，从而为录制文件中的每一个事件赋予一个标签——例如「汽车」「行人」或「噪声」。

本指南面向**从未使用过本软件的人**。每一项任务都被拆分成简短的编号步骤，大多数界面都配有图片。你不需要任何编程知识就能跟着做。

<figure markdown="span">
  ![Event Label Studio 在 3D 视图中显示一段录制文件](assets/06-project-3d.png){ .glb }
  <figcaption>Event Label Studio 在 3D 视图中加载了一段录制文件。</figcaption>
</figure>

## 三段动画，快速看懂原理

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="动画：神经形态相机是什么" loading="lazy"></iframe>
  <figcaption>普通相机按时钟把整块传感器整片读出。神经形态相机不是这样：每个像素各自盯着自己的亮度，只在亮度发生变化时才上报，各报各的，精确到微秒。</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="动画：为什么需要时间轴" loading="lazy"></iframe>
  <figcaption>把录制文件压平成一张图，两个物体会混在一起；给事件加上它们本来的时间轴，二者就落到了不同的层上。</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="动画：一次完整的标注流程" loading="lazy"></iframe>
  <figcaption>一次标注从头到尾：导入录制文件、定义类别、过滤、选择标注方式、检查、导出。</figcaption>
</figure>

三段动画都会自动循环播放。点击可以暂停或继续。

## 你可以用它做什么？

<div class="grid cards" markdown>

-   :material-cursor-default-click: __手动选择并标注事件__

    在成组的事件周围绘制框选、圈选或套索形状，并把它们分配给某个标签。参见 [选择工具](labelling/selection.md)。

-   :material-auto-fix: __一键标注整个物体__

    **魔棒 (Wand)** 会从单次点击开始扩展选区，直到覆盖整个运动的物体。参见 [魔棒](labelling/wand.md)。

-   :material-motion-play: __跨时间追踪一个物体__

    **传播追踪 (Propagation tracking)** 会在整段录制文件中追踪一个物体，这样你就不必在每一帧里重新选择它。参见 [传播追踪](labelling/tracking.md)。

-   :material-robot-happy: __让 AI 助手帮忙__

    可选的 **AI 模式** 会从你已经做好的标签中学习，并替你标注剩下的部分。参见 [AI 模式的作用](ai/overview.md)。

-   :material-export: __导出用于机器学习__

    把你的标签保存为 `.npz`、`.ply` 或 `.csv`，可直接用于训练模型。参见 [导出标签与数据](projects/export.md)。

</div>

## 初次使用？从这些开始

1. [要求与安装](getting-started/installation.md) — 你需要准备什么以及如何完成设置。
2. [启动应用](getting-started/launching.md) — 如何启动本软件。
3. [快速上手：你的第一批标签](getting-started/quick-start.md) — 大约十分钟标注你的第一个物体。
4. [界面速览](getting-started/interface.md) — 逐一游览界面的每个部分。

!!! tip "如何阅读本指南"
    各页面按顶部分组排列（**Getting started**、**Viewing data**、**Labelling** 等）。第一次使用时，在每个分组内请按顺序逐页阅读。之后，你可以用顶部的搜索框直接跳到你需要的功能。

!!! note "关于用词的说明"
    任何你要点击的内容都用**粗体**表示，例如 **File → Import…**。你要按下的按键会像 ++ctrl+z++ 这样显示。屏幕上的确切文字会写在「引号」里。
