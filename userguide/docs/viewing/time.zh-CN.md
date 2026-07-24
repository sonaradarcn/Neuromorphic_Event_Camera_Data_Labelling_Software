# 在时间中移动

一段事件相机录制文件并不是单张图片——它是随时间展开的。Event Label
Studio 提供了两种在时间中移动的方式：3D 视图中的**时间滚动 (Time scroll)** 工具，
以及 XY 视图中的**播放条 (playback bar)**。

## 时间滚动（3D 视图）

**时间滚动 (Time scroll)** 工具让你沿着 3D 点云的时间轴滑动一个预览平面，
这样你就能看到场景在某个选定时刻的样子。

1. 在**工具栏 (toolbar)** 上，点击**时间滚动 (Time scroll)** 以启用它。
2. 滚动鼠标滚轮以**沿 T（时间）轴**滚动。→ 点云中会出现一个**蓝色的 XY
   平面**，显示那个时刻的帧预览。

<figure markdown="span">
  ![3D 点云中的蓝色时间滚动平面](../assets/20-time-scroll.png){ .glb }
  <figcaption><strong>时间滚动 (Time scroll)</strong> 平面。蓝色平面标记目标时间并预览该处的帧。</figcaption>
</figure>

!!! tip
    屏幕上的提示概括得很到位：*“Enable, then scroll along the T axis — the target
    time shows as a blue XY plane with a frame preview.”*

## 播放条（XY 视图）

切换到 **XY** 视图，主视图底部就会出现一个**播放条 (playback bar)**。它像播放
视频一样让录制文件随时间向前播放。

<figure markdown="span">
  ![XY 视图中的播放条](../assets/19-playback-bar.png){ .glb }
  <figcaption>播放条。你可以从这里播放、逐帧步进，以及设置速度和帧窗口。</figcaption>
</figure>

控件如下：

| 控件 | 作用 |
| --- | --- |
| **播放 / 暂停 (Play / Pause)** | 开始或停止播放。 |
| **回到开头 (Go to Start)** | 跳到录制文件的开头。 |
| **后退一帧 (Step Back)** | 后退一帧。 |
| **前进一帧 (Step Forward)** | 前进一帧。 |
| **跳到结尾 (Go to End)** | 跳到录制文件的结尾。 |
| **速度 (Speed)** | 播放的快慢。 |
| **帧窗口 (Window)** | 每一帧所显示的时长。 |

### 用键盘播放和暂停

按 ++space++ 即可**播放**或**暂停**，无需去动鼠标。

!!! note "空格键只在正确的模式下有效"
    ++space++ 快捷键只有在你处于 **XY** 视图且**平移 (Pan)** 工具
    处于激活状态时才能播放和暂停。如果没有反应，请检查视图切换开关和工具栏。

<figure markdown="span">
  ![正在播放录制文件的 XY 视图](../assets/07-project-xy.png){ .glb }
  <figcaption>在 XY 视图中回放。调整<strong>速度 (Speed)</strong> 和<strong>帧窗口 (Window)</strong> 以适应录制文件。</figcaption>
</figure>

---

下一步：[选择工具](../labelling/selection.md)。
