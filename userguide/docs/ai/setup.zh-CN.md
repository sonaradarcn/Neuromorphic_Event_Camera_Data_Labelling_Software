# 安装设置

在使用 [AI 模式](overview.md)之前，你需要额外安装两样东西并把它开启。这些设置只需做一次。整个页面都是可选的——如果你不打算使用 AI 助手，可以跳过。

<figure markdown="span">
  ![设置 → MCP，显示安装状态、安装指南和“允许 MCP”开关](../assets/29-settings-mcp.png){ .glb }
  <figcaption>设置 → MCP 会显示安装状态、一份安装指南以及“允许 MCP”开关。</figcaption>
</figure>

## 第 1 步 —— 安装额外的 Python 包

AI 模式需要两个**不**属于标准安装的 Python 包。在激活了本工程 conda 环境的终端里，运行：

```bash
pip install pillow "mcp[cli]"
```

!!! note
    如果你在[安装](../getting-started/installation.md)时已经做过这一步，就可以跳过。

## 第 2 步 —— 打开 设置 → MCP

1. 在菜单栏上，点击 **设置 (Settings)**。设置窗口随即打开。
2. 选择 **MCP** 部分。

面板会显示当前的**安装状态**，包含两项检查：

- **“.mcp.json registered”** —— AI 助手已经知道如何连接到本应用。
- **“mcp Python package installed”** —— 第 1 步安装的包已经存在。

## 第 3 步 —— 在你的 AI 助手中注册

如果状态尚未完成，面板会提供一份**安装指南 (Install guide)** —— 一段现成的提示词，交给你的 AI 编程助手即可：

> *“把这段提示词粘贴进 Claude Code，它就会自动安装并注册 MCP。”*

1. 点击 **复制 (Copy)** 来复制这段提示词。
2. 把它粘贴进你的 AI 编程助手（例如 Claude Code）。
3. 让助手运行——它会替你安装并注册 MCP。
4. **重启你的 AI 助手**，让它加载这个新注册。

## 第 4 步 —— 允许 AI 操作

即使安装完成，AI 在你允许之前也不会做任何事：

1. 回到 **设置 → MCP**，开启 **“允许 MCP 操作 (Allow MCP to operate)”**。

!!! warning "安全开关"
    当 **“允许 MCP 操作”** 处于**关闭**状态时，*“所有 MCP 标注操作都会被拒绝。”* 只要你没有正在运行 AI 会话，就让它保持关闭。你随时都可以把它关掉来停止助手。

## 准备就绪

安装好包、注册好 MCP 并开启 **“允许 MCP 操作”** 之后，你就可以运行一次会话了。参见
[运行一次 AI 标注会话](using.md)。
