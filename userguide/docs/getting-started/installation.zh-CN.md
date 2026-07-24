# 要求与安装

本页说明你的电脑需要具备哪些条件，以及如何首次安装 Event Label Studio。这些操作只需做一次。

## 你需要什么

| 项目 | 说明 |
| --- | --- |
| **操作系统** | Windows、macOS 或 Linux。Windows 有一键启动器；其他系统用两条命令启动应用。 |
| **一个网页浏览器** | 推荐使用 Google Chrome。应用在浏览器中运行。 |
| **Python 3.10** | 通过 *conda* 环境安装（下文会解释）。 |
| **Node.js 18 或更高版本** | 用于运行你在浏览器中看到的那部分应用。 |
| **你的录制文件** | 一个或多个 `.es` 格式的事件相机录制文件。 |

!!! info "什么是 conda？"
    *Conda* 是一款免费工具，它会安装 Python 以及软件所需的所有额外组件，而不会干扰你电脑上的其他任何东西。如果你还没有它，请先从官方网站安装 **Miniconda**。

## 第 1 步 — 下载软件

从 GitHub 下载或克隆本项目：

```bash
git clone https://github.com/sonaradarcn/Event-Label-Studio.git
cd Event-Label-Studio
```

如果你拿到的是一个 `.zip` 文件，请解压它，并在终端中打开解压出来的文件夹。

## 第 2 步 — 创建 Python 环境

在项目文件夹内运行：

```bash
conda env create -f environment.yml
conda activate eventcamera-blender
```

第一条命令会读取随附的 `environment.yml` 文件，并连同后端所需的每个软件包一起安装 Python 3.10（Flask、NumPy、SciPy 等）。这可能需要几分钟。第二条命令会把你的终端切换到这个新环境，它现在叫做 **eventcamera-blender**。

## 第 3 步 — 安装浏览器部分

```bash
cd prototype/frontend
npm install
cd ../..
```

这会下载界面所用的软件包。它同样只需做一次。

## 第 4 步（可选）— 启用 AI 助手

AI 辅助标注模式需要两个额外的 Python 软件包，它们**不**包含在 `environment.yml` 中：

```bash
pip install pillow "mcp[cli]"
```

你现在可以跳过这一步，等以后决定尝试 AI 模式时再做。AI 设置的其余部分请参见 [进行设置](../ai/setup.md)。

## 第 5 步 — 添加你的录制文件

把你的 `.es` 录制文件放到项目内的这个文件夹里：

```
event_camera_get_started/recordings/
```

之后，当你在应用中导入录制文件时，它们就会出现。

---

安装完成。下一步：[启动应用](launching.md)。

!!! warning "没有密码保护"
    Event Label Studio 没有登录或密码。请只在你自己的电脑或受信任的网络上运行它。如果你需要从另一台机器访问它，请使用 [启动应用](launching.md#running-on-a-remote-server) 中介绍的 SSH 隧道方法。
