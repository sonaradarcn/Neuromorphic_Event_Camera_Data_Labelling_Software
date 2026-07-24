# 3D 视图与 XY 视图

Event Label Studio 用两种方式显示你的录制文件：一个可以自由旋转的 **3D** 点云，
以及一个看起来像普通相机画面的平面 **XY** 图像。你可以随时在两者之间
切换，而你的标签在两种视图中都保持完全一致。

## 在 3D 与 XY 之间切换

**3D | XY** 切换开关位于**工具栏 (toolbar)** 的右侧。

<figure markdown="span">
  ![3D 视图中的工具栏](../assets/08-toolbar.png){ .glb }
  <figcaption><strong>3D</strong> 视图中的工具栏。视图切换开关在右侧，紧挨着点大小滑块。</figcaption>
</figure>

- 点击 **3D** 查看以时间为一条轴的完整点云。
- 点击 **XY** 查看平面图像平面。

## 3D 视图

在 3D 视图中，录制文件是一团点云。每个点都是一个事件，按照它的
水平位置 (x)、垂直位置 (y) 和**时间** (t) 放置。因为时间是一条
轴，所以一个移动的物体会呈现为一条贯穿点云的**条带**——这让
整个物体很容易被看到和选中。

<figure markdown="span">
  ![3D 视图中的录制文件](../assets/06-project-3d.png){ .glb }
  <figcaption>3D 视图。因为时间是其中一条轴，移动的物体会呈现为斜向的条带。</figcaption>
</figure>

要在点云中移动，请使用**平移 (Pan)** 工具（默认工具）和你的鼠标：

| 操作 | 方法 |
| --- | --- |
| **环绕（旋转）** | 按住鼠标左键并拖动。 |
| **平移（滑动）** | 用鼠标中键拖动。 |
| **缩放** | 滚动鼠标滚轮。 |

!!! tip "迷失方向了？"
    慢慢旋转。先稍微环绕一下，再缩放，然后再环绕，比快速旋转
    点云更有帮助。

## XY 视图

**XY** 视图把点云压平到图像平面上，因此它看起来就像相机拍出的
一张图片。这里时间不再是一条轴；你改用底部的**播放条 (playback bar)**
在时间中移动。

<figure markdown="span">
  ![带播放条的 XY 视图中的录制文件](../assets/07-project-xy.png){ .glb }
  <figcaption>XY 视图。它看起来像一帧相机画面，下方带有播放条。</figcaption>
</figure>

XY 视图是**播放**录制文件以及使用**圈选 (Circle)** 工具和
[传播追踪](../labelling/tracking.md)的最佳位置。播放控件请参阅
[在时间中移动](time.md)。

## 校正 XY 图像的方向

如果录制文件显示为旋转或镜像的，**XY** 工具栏提供了额外的按钮来
修正它。这些按钮只改变图像的*显示*方式——它们不会改动你的数据或
标签。

<figure markdown="span">
  ![带圈选、旋转、上下翻转和左右翻转的 XY 工具栏](../assets/08b-toolbar-xy.png){ .glb }
  <figcaption>XY 工具栏增加了<strong>圈选 (Circle)</strong> 工具以及<strong>旋转 (Rotate)</strong>、<strong>上下翻转 (Flip Y)</strong> 和<strong>左右翻转 (Flip X)</strong> 控件。</figcaption>
</figure>

| 控件 | 作用 |
| --- | --- |
| **旋转 (Rotate)** | 把图像旋转 **0°、90°、180°** 或 **270°**。 |
| **上下翻转 (Flip Y)** | 把图像上下镜像。 |
| **左右翻转 (Flip X)** | 把图像左右镜像。 |

!!! note
    这些方向控件只存在于 **XY** 工具栏上。如果你看不到它们，请先切换
    到 XY 视图。

---

下一步：[颜色、点大小与面板](display.md)。
