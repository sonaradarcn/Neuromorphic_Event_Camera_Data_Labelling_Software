# 导入录制文件

在标注任何内容之前，你需要先把一个录制文件载入 Event Label Studio。
这一步叫做**导入**。每个录制文件只需导入一次；之后这个录制文件就会
变成一个可以随时重新打开的**工程 (project)**。

!!! note "录制文件放在哪里"
    Event Label Studio 会从工程内的
    `event_camera_get_started/recordings/` 文件夹读取 `.es` 录制文件。如果你的录制文件
    还没放在那里，请参阅 [环境要求与安装](../getting-started/installation.md#step-5-add-your-recordings)。

## 导入一个录制文件

1. 在菜单栏点击**文件 (File) → 导入… (Import…)**。→ 会打开一个文件选择器。

    <figure markdown="span">
      ![打开的文件菜单，其中导入项被高亮](../assets/02-menu-file.png){ .glb }
      <figcaption><strong>文件 (File)</strong> 菜单。每次导入都从这里开始。</figcaption>
    </figure>

2. 选择你想要的 `.es` 录制文件并确认。→ 会出现一个 **Name project** 对话框。
3. 为工程输入一个名称，然后确认。

<figure markdown="span">
  ![Name project 对话框](../assets/05-name-project-dialog.png){ .glb }
  <figcaption><strong>Name project</strong> 对话框。这个名称在应用中用来标识该工程。</figcaption>
</figure>

## 名称与工程是如何工作的

你输入的名称不仅仅是给工程贴个标签——它还决定了你是在
创建一个新工程，还是打开一个已有工程。

| 你输入的内容 | 会发生什么 |
| --- | --- |
| 一个**新**名称 | 创建一个全新的、独立的工程。 |
| **同一个**录制文件但用**不同**的名称 | 创建一个**独立**的工程，拥有它自己的标签。 |
| 一个**已经存在**的名称 | 会**打开已有的工程**，而不是重新导入。 |

!!! tip "同一个录制文件，两次标注尝试"
    因为同一个录制文件用不同的名称会生成一个独立的工程，所以你可以
    把同一份数据的两次独立标注尝试并排保存。

当你输入一个已被占用的名称时，应用会明确地告诉你：

> 已存在同名工程——将打开该工程，而不是重新导入。

## 新工程从空白开始

一个新导入的工程**没有预设标签**——标签方案是空的。你需要
在左侧面板的**标签 (Labels)** 区自己创建第一个类别。请参阅
[管理标签](../labelling/labels.md)。

## 加载时你会看到什么

打开一个录制文件需要一点时间，尤其是较大的文件。应用会显示一连串
简短的进度消息，让你知道它正在工作：

- *“Opening dataset”*
- *“Loading points”*
- *“Starting backend cache task”*
- *“Building GPU buffers”*
- *“Cache ready”*

旁边还会显示**已用时间**。加载完成后，你的录制文件就会出现在
3D 视图中。

!!! warning "大录制文件更慢"
    大约在 **2000 万个事件**以内的录制文件可以流畅地交互。更大的
    录制文件仍然能打开，但加载和在其中移动会更慢。

## 之后重新打开工程

你不需要把一个录制文件导入两次。要回到一个你已经创建的工程，请使用
**最近工程 (Recent Projects)** 子菜单。

1. 点击**文件 (File) → 最近工程 (Recent Projects)**。→ 一个子菜单会列出应用能找到的每个工程。

    <figure markdown="span">
      ![最近工程子菜单](../assets/03-menu-recent.png){ .glb }
      <figcaption><strong>最近工程 (Recent Projects)</strong> 子菜单列出了你可以打开的工程。</figcaption>
    </figure>

2. 点击你想要的工程。→ 它会立即打开。

如果你还没有创建任何工程，子菜单只会显示 **(empty)**。你可以用
**Clear Recent Projects** 来清理这个列表。

!!! note "深入管理工程"
    要重命名、导出、在文件夹中显示或删除一个工程，请使用**工程管理
    (Project Manager)**（**文件 (File) → Project Manager…**）。请参阅
    [工程管理](../projects/manager.md)。

---

下一步：[3D 视图与 XY 视图](views.md)。
