# 快速上手：你的第一批标签

本页带你从头开始标注你的第一个物体，从冷启动一直到保存文件，大约需要**十分钟**。请按顺序完成每一步——不预设任何前提。

到最后，你将已经导入了一段录制文件、创建了一个标签、选择了一个物体、把标签分配给它，并导出了结果。

!!! note "开始之前"
    请确保应用已[安装](installation.md)并[运行](launching.md)。你应该能在浏览器的 **http://127.0.0.1:5173** 看到 Event Label Studio 已打开。

## 第 1 步 — 从空白界面开始

当应用打开且没有加载任何工程时，你会看到一个大体空白的窗口，顶部是菜单栏。

<figure markdown="span">
  ![加载工程之前空白的 Event Label Studio 窗口](../assets/01-landing-empty.png){ .glb }
  <figcaption>着陆界面。一切都从 <strong>File</strong> 菜单开始。</figcaption>
</figure>

## 第 2 步 — 导入一段录制文件

1. 在菜单栏点击 **File → Import…**。→ 会打开一个文件选择器。
2. 选择你的一个 `.es` 录制文件并确认。→ 会出现一个 **Name project** 对话框。
3. 为这个工程输入一个简短的名字，例如 `my-first-project`，然后确认。

<figure markdown="span">
  ![要求输入工程名的 Name project 对话框](../assets/05-name-project-dialog.png){ .glb }
  <figcaption><strong>Name project</strong> 对话框。这个名字就是你日后找到该工程的方式。</figcaption>
</figure>

!!! tip "名字会创建独立的工程"
    用**不同**的名字导入**同一段**录制文件，会得到一个独立的工程。如果你输入一个已经存在的名字，应用会提示你：*"A project with this name already exists — it will be opened instead of re-imported."*

现在应用会加载录制文件。你会看到一些简短的进度信息，例如 *"Opening dataset"*、*"Loading points"* 和 *"Building GPU buffers"*，并显示已用时间。对于较大的录制文件，这可能需要一点时间。

## 第 3 步 — 在 3D 中查看你的录制文件

加载完成后，你的录制文件会在 **3D 视图** 中显示为一团点云。每个点都是单个事件，由它的水平位置（x）、垂直位置（y）和时间（t）来定位。

<figure markdown="span">
  ![在 3D 视图中加载的一段录制文件](../assets/06-project-3d.png){ .glb }
  <figcaption>显示为 3D 点云的一段录制文件。时间沿其中一个轴延伸，因此运动的物体会呈现为条状拖尾。</figcaption>
</figure>

在点云中移动视角：

- **旋转（环绕）：** 按住鼠标左键并拖动。
- **缩放：** 滚动鼠标滚轮。
- **平移 (Pan)：** 用鼠标中键拖动。

转动点云，直到你能辨认出一个运动的物体——它通常看起来像一条斜向的点状拖尾。

## 第 4 步 — 创建一个标签

新工程一开始**没有任何标签**，所以第一个由你自己来创建。

1. 查看**左侧面板**。在靠底部的位置找到 **Labels** 部分。
2. 点击 **New label…** 框，输入一个类别名，例如 `Vehicle`，然后按 ++enter++。→ 列表中会出现一个名为 "Vehicle" 的彩色小标签块。

<figure markdown="span">
  ![显示新建 Vehicle 标签的左侧面板](../assets/15-labels-panel.png){ .glb }
  <figcaption>创建 "Vehicle" 标签后的左侧面板。它的颜色是自动分配的。</figcaption>
</figure>

你刚刚创建的标签现在是**当前活动**标签——也就是你分配选区时将会应用的那个标签。

## 第 5 步 — 选择物体

1. 在**工具栏**上点击 **Box** 工具（或按 ++b++）。
2. 在你于第 3 步中找到的物体周围拖出一个矩形。→ 框内的点会变为选中高亮色。

<figure markdown="span">
  ![在 3D 点云的一部分上绘制的框选](../assets/12-box-selection.png){ .glb }
  <figcaption>一次框选。只有矩形内部的点会被选中。</figcaption>
</figure>

!!! tip "漏选了一些点？"
    按住 ++shift++ 再次拖动，可向选区**添加**更多点。按住 ++ctrl++ 拖动可**移除**点。普通拖动则会替换整个选区。

## 第 6 步 — 分配标签

在选中物体的状态下，给它分配 "Vehicle" 标签：

- 按 ++enter++，**或者**
- 点击 **Labels** 部分里的 **Assign Selected** 按钮。

→ 选中的点会呈现该标签的颜色。你刚刚标注了你的第一个物体。

## 第 7 步 — 查看标签直方图

打开**右侧面板**，查看 **Label Histogram**。它会显示现在每个标签各带有多少个事件。

<figure markdown="span">
  ![显示 Vehicle 标签计数的标签直方图](../assets/15b-label-histogram.png){ .glb }
  <figcaption>标签直方图。每根柱子统计分配给该标签的事件数。</figcaption>
</figure>

左侧面板的 **Statistics** 部分也会更新，显示事件的**总计 (Total)** 数量以及仍**未标注 (Unlabelled)** 的数量。

## 第 8 步 — 出错了？撤销

如果你标注错了点，按 ++ctrl+z++ 来**撤销**。再按一次可继续往前退。要重做，按 ++ctrl+y++。每一个标注操作都可以撤销，所以尽管放心去尝试。

## 第 9 步 — 导出你的标签

当你满意时，把标签导出到一个文件。（你的标注会随着操作自动保存在工程中；导出则会生成一个文件，供在别处使用。）

1. 点击 **File → Export Labels…**。→ 会打开导出对话框。
2. 勾选你想要的格式：**.npz (labels)**、**.ply (point cloud)** 或 **.csv (table)**。
3. 确认导出。

!!! note "关于键盘快捷键"
    菜单在 **Export Labels…** 旁边显示了 ++ctrl+e++，但该快捷键在此版本中未启用。请始终从菜单使用 **File → Export Labels…**。

这就是完整的流程：**导入 → 标注 → 导出**。恭喜你！

## 接下来去哪

<div class="grid cards" markdown>

-   :material-view-dashboard-outline: __了解界面__

    逐一游览窗口的每个部分。参见 [界面速览](interface.md)。

-   :material-cursor-default-click: __更多选择方式__

    框选、圈选和套索工具，以及添加/减去修饰键。参见 [选择工具](../labelling/selection.md)。

-   :material-tag-multiple: __使用多个标签__

    创建类别、在它们之间切换并管理它们。参见 [管理标签](../labelling/labels.md)。

-   :material-auto-fix: __一键标注整个物体__

    魔棒会从单个点开始扩展选区。参见 [魔棒](../labelling/wand.md)。

</div>
