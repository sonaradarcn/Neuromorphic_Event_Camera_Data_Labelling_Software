# 设置参考

所有可调整的项目都集中在一个地方。在菜单栏上，点击**设置 (Settings)** 打开设置窗口，
然后在侧边选择一个分区。本页依次介绍每个分区。

## 显示 (Display)

控制点云 (point cloud) 的外观。

<figure markdown="span">
  ![设置 (Settings) → 显示 (Display)，带有“未标注点颜色”拾色器和“极性对比度”滑块](../assets/26-settings-display.png){ .glb }
  <figcaption>设置 (Settings) → 显示 (Display)。</figcaption>
</figure>

- **未标注点颜色 (Unlabelled colour)**——用于尚未标注事件的拾色器。选一个能从你的标签中
  醒目区分出来的色调。
- **极性对比度 (Polarity contrast)**——一个滑块，用于*“让 ON 更亮、OFF 更暗——区分
  极性。”* 调高它可以更容易地区分变亮和变暗的事件。

## 通用 (General)

语言、外观和图形。

<figure markdown="span">
  ![设置 (Settings) → 通用 (General)，带有语言、主题和 GPU 控件](../assets/27-settings-general.png){ .glb }
  <figcaption>设置 (Settings) → 通用 (General)。</figcaption>
</figure>

### 语言 (Language)

界面提供**十种**语言：

| 语言 | 备注 |
| --- | --- |
| **English (US)** | — |
| **English (UK)** | — |
| **简体中文** (Simplified Chinese) | — |
| **繁體中文** (Traditional Chinese) | — |
| **Français** | AI 翻译（见下文） |
| **Deutsch** | AI 翻译 |
| **日本語** (Japanese) | AI 翻译 |
| **한국어** (Korean) | AI 翻译 |
| **हिन्दी** (Hindi) | AI 翻译 |
| **العربية** (Arabic) | AI 翻译；**从右到左**布局 |

!!! note "关于翻译"
    对于除英语和中文之外的每一种语言，应用都会显示：*“此翻译由 AI 语言模型生成，可能包含
    不准确之处。”* **阿拉伯语**采用**从右到左**的布局。

### 主题 (Theme)

在**深色 (Dark)** 和**浅色 (Light)** 外观之间切换，以适应你的房间和屏幕。

<figure markdown="span">
  ![深色主题下的 Event Label Studio](../assets/32-dark-theme.png){ .glb }
  <figcaption>应用于整个应用程序的深色主题。</figcaption>
</figure>

### GPU

按名称显示**当前**显卡。点击**更改 (Change…)** 可以选择另一块显卡来绘制点云。
[状态栏](../getting-started/interface.md)始终显示实际使用的显卡。

## 工程 (Projects)

此分区就是**工程管理 (Project Manager)**，你可以在这里打开、重命名、导出和删除你的工程。
它有专门的页面进行完整说明：
[工程管理](../projects/manager.md)。

## MCP

此分区管理可选的 **AI 助手**——包括安装状态、安装指南和 **“允许 MCP 操作 (Allow MCP to
operate)”** 开关。它有专门的页面进行说明：
[配置方法](../ai/setup.md)。

<figure markdown="span">
  ![设置 (Settings) → MCP](../assets/29-settings-mcp.png){ .glb }
  <figcaption>设置 (Settings) → MCP。详情参见 AI 设置页面。</figcaption>
</figure>

## 快捷键 (Shortcuts)

一份列出所有键盘快捷键的参考清单。同样的清单也出现在它自己的页面上：
[键盘快捷键](../reference/shortcuts.md)。

<figure markdown="span">
  ![设置 (Settings) → 快捷键 (Shortcuts)](../assets/30-settings-shortcuts.png){ .glb }
  <figcaption>设置 (Settings) → 快捷键 (Shortcuts)。</figcaption>
</figure>

## 关于 (About)

显示应用的**版本号**和简短说明，以及指向**文档 (Documentation)** 和项目
**GitHub** 页面的链接。

<figure markdown="span">
  ![设置 (Settings) → 关于 (About)，带有版本号和链接](../assets/31-settings-about.png){ .glb }
  <figcaption>设置 (Settings) → 关于 (About)。</figcaption>
</figure>

!!! tip "查看你的版本"
    如果你在 GitHub 上报告问题，请附上这里显示的版本号——它有助于确定你运行的是哪个
    发布版本。

---

**相关页面：** [工程管理](../projects/manager.md) ·
[配置 AI 模式](../ai/setup.md) · [键盘快捷键](../reference/shortcuts.md)
