# 需求與安裝

!!! info "機器翻譯"
    本翻譯由生成式 AI 模型生成，可能存在不準確之處。

本頁說明你的電腦需要具備什麼，以及如何第一次安裝 Event Label
Studio。你只需要做這一次。

## 你需要什麼

| 項目 | 詳細說明 |
| --- | --- |
| **作業系統** | Windows、macOS 或 Linux。Windows 有一鍵啟動器；其他系統則用兩道指令啟動應用程式。 |
| **網頁瀏覽器** | 建議使用 Google Chrome。應用程式在瀏覽器內執行。 |
| **Python 3.10** | 透過 *conda* 環境安裝（下方說明）。 |
| **Node.js 18 或更新版本** | 用於執行你在瀏覽器中看到的那部分應用程式。 |
| **你的錄製檔** | 一個或多個 `.es` 格式的事件相機錄製檔。 |

!!! info "什麼是 conda？"
    *Conda* 是一款免費工具，它會安裝 Python 以及本軟體所需的所有額外
    元件，而不會干擾你電腦上的其他任何東西。如果你還沒有它，
    請先從官方網站安裝 **Miniconda**。

## 步驟 1 — 下載軟體

從 GitHub 下載或複製（clone）此專案：

```bash
git clone https://github.com/sonaradarcn/Event-Label-Studio.git
cd Event-Label-Studio
```

如果你拿到的是 `.zip` 檔，請將它解壓縮，然後在終端機中開啟解壓後的
資料夾。

## 步驟 2 — 建立 Python 環境

在專案資料夾內執行：

```bash
conda env create -f environment.yml
conda activate eventcamera-blender
```

第一道指令會讀取隨附的 `environment.yml` 檔案，並安裝 Python 3.10
以及後端所需的每一個套件（Flask、NumPy、SciPy 等）。這可能
需要幾分鐘。第二道指令會將你的終端機切換到那個新
環境，它現在名為 **eventcamera-blender**。

## 步驟 3 — 安裝瀏覽器部分

```bash
cd prototype/frontend
npm install
cd ../..
```

這會下載介面所使用的套件。它同樣也只需要做一次。

## 步驟 4（可選）— 啟用 AI 助理

AI 輔助標註模式需要兩個額外的 Python 套件，它們**不**屬於
`environment.yml`：

```bash
pip install pillow "mcp[cli]"
```

你現在可以先略過這一步，之後若決定嘗試 AI 模式再做。其餘的 AI
設定請參閱 [設定方式](../ai/setup.md)。

## 步驟 5 — 加入你的錄製檔

把你的 `.es` 錄製檔放到專案內的這個資料夾中：

```
event_camera_get_started/recordings/
```

當你在應用程式中匯入錄製檔時，它們就會出現。

---

安裝完成。接下來：[啟動應用程式](launching.md)。

!!! warning "沒有密碼保護"
    Event Label Studio 沒有登入或密碼機制。請只在你自己的電腦或
    受信任的網路上執行它。如果你需要從另一台機器連線，請使用
    [啟動應用程式](launching.md#running-on-a-remote-server) 中所述的 SSH 通道方法。
