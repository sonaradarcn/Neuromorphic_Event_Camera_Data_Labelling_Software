# 颜色、点大小与面板

本页介绍点云是如何着色的、如何改变点的大小，以及如何把侧边面板
折叠起来以获得更多空间。这些设置只改变录制文件的**外观**——它们
永远不会改变你的数据或标签。

## 按极性着色

每个事件都有一个**极性 (polarity)**：它要么是一个 **ON** 事件（亮度上升），
要么是一个 **OFF** 事件（亮度下降）。Event Label Studio 会按极性给**未标注**的
事件着色，让你能读懂场景的结构。

<figure markdown="span">
  ![按极性着色的点云](../assets/11-color-polarity.png){ .glb }
  <figcaption>按极性着色：<strong>ON</strong> 事件为橙色，<strong>OFF</strong> 事件为蓝色。</figcaption>
</figure>

| 极性 | 颜色 |
| --- | --- |
| **ON**（亮度上升） | 橙色 |
| **OFF**（亮度下降） | 蓝色 |

一旦你给事件分配了标签，它们就会改用该**标签**的颜色，而不再使用
极性颜色。

!!! note "没有按时间着色的选项"
    在此版本中，未标注的事件只能按**极性**着色。没有按时间戳给它们
    着色的开关。

### 调整极性颜色

有两个设置控制极性的外观。从菜单栏打开**设置 (Settings)**，进入
**显示 (Display)** 区。

- **未标注点颜色 (Unlabelled colour)** —— 为未标注事件提供的取色器。
- **对比度 (Polarity contrast)** —— 一个滑块，让 ON 事件更亮、OFF 事件更暗，
  帮助你区分两者。

## 点大小

如果点看起来太小、太稀疏，或太大、太密集，请调整**工具栏 (toolbar)** 上的
**点大小 (Point size)** 滑块。

<figure markdown="span">
  ![显示点大小滑块的工具栏](../assets/08-toolbar.png){ .glb }
  <figcaption><strong>点大小 (Point size)</strong> 滑块位于工具栏右侧。</figcaption>
</figure>

- 把滑块向**左**拖动可让点变小，向**右**拖动可让点变大。
- 范围大约从 **×0.2** 到 **×3.0**。

!!! tip "你的选择会被记住"
    你设置的点大小会**跨会话保留**，因此你不必每次打开应用都重新
    设置一遍。

## 折叠侧边面板

要给主视图更多空间，你可以把左侧或右侧面板折叠起来。

1. 找到面板内侧边缘上的小按钮 **‹** 或 **›**。
2. 点击它。→ 面板会折叠起来，主视图随之变大。
3. 再次点击同一个按钮可以把面板重新展开。

<figure markdown="span">
  ![带折叠按钮的左侧面板](../assets/09-left-panel.png){ .glb }
  <figcaption>面板边缘上的 <strong>‹</strong> 和 <strong>›</strong> 按钮可以把面板折叠起来。</figcaption>
</figure>

!!! note "各项设置在哪里"
    - **点大小 (Point size)** 在**工具栏 (toolbar)** 上。
    - **未标注点颜色 (Unlabelled colour)** 和**对比度 (Polarity contrast)** 在**设置 → 显示 (Settings → Display)** 里。
    - **左侧面板**本身只包含**数据集 (Dataset)**、**统计 (Statistics)** 和**标签 (Labels)**——
      里面没有任何颜色控件。

---

下一步：[在时间中移动](time.md)。
