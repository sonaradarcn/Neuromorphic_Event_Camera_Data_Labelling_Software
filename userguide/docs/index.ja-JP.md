# Event Label Studio — ユーザーガイド

!!! info "機械翻訳"
    この翻訳は AI 言語モデルによって生成されており、不正確な内容が含まれる場合があります。

ようこそ！**Event Label Studio**（ELS）は、**イベントカメラの録画にラベルを付ける**ためのツールです。録画を、回転・選択・ペイントできるインタラクティブな 3 次元ポイントクラウドとして表示することで、録画内のすべてのイベントに、たとえば「車」「歩行者」「ノイズ」といったラベルを付けられます。

このガイドは、**このソフトウェアを一度も使ったことがない方**に向けて書かれています。すべての作業が小さな番号付きの手順に分かれており、ほとんどの画面には図が添えられています。このガイドに従うのにプログラミングの知識は一切必要ありません。

<figure markdown="span">
  ![3D ビューで録画を表示している Event Label Studio](assets/06-project-3d.png){ .glb }
  <figcaption>3D ビューに録画を読み込んだ Event Label Studio。</figcaption>
</figure>

## 3 つのアニメーションで見る仕組み

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m9-sensor.html" title="アニメーション：ニューロモルフィックカメラとは" loading="lazy"></iframe>
  <figcaption>通常のカメラはクロックに従ってセンサー全体を一括で読み出します。ニューロモルフィックカメラは違い、各画素が自分の明るさを見張り、その明るさが変化したときにだけ、それぞれ独立にマイクロ秒精度で報告します。</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m1-concept.html" title="アニメーション：なぜ時間軸が必要なのか" loading="lazy"></iframe>
  <figcaption>録画を 1 枚の画像に押しつぶすと 2 つの物体は混ざってしまいますが、イベント本来の時間軸を与えると別々の層に分かれます。</figcaption>
</figure>

<figure class="anim-figure" markdown="span">
  <iframe class="anim" src="../assets/anim/m8-workflow.html" title="アニメーション：ラベル付けの一連の流れ" loading="lazy"></iframe>
  <figcaption>ラベル付けの最初から最後まで：録画の読み込み、クラスの定義、フィルタ、ラベル付け方法の選択、確認、エクスポート。</figcaption>
</figure>

3 つのアニメーションはいずれも自動で再生され、繰り返します。クリックすると一時停止・再開できます。

## このツールでできること

<div class="grid cards" markdown>

-   :material-cursor-default-click: __イベントを手作業で選択してラベル付け__

    イベントのまとまりをボックス・円・投げ縄で囲んで、ラベルに割り当てます。[選択ツール](labelling/selection.md) を参照してください。

-   :material-auto-fix: __ワンクリックでオブジェクト全体をラベル付け__

    **ワンド (Wand)** は、1 回のクリックから選択範囲を広げて、動いているオブジェクト全体を覆います。[ワンド](labelling/wand.md) を参照してください。

-   :material-motion-play: __時間をまたいでオブジェクトを追跡__

    **伝播トラッキング (Propagation tracking)** は録画全体にわたってオブジェクトを追いかけるので、フレームごとに選択し直す必要がありません。[伝播トラッキング](labelling/tracking.md) を参照してください。

-   :material-robot-happy: __AI アシスタントの手を借りる__

    オプションの **AI モード** は、すでに付けたラベルから学習し、残りのラベル付けを代わりに行います。[AI モードの動作](ai/overview.md) を参照してください。

-   :material-export: __機械学習向けにエクスポート__

    ラベルを `.npz`、`.ply`、`.csv` として保存し、モデルの学習にすぐ使えます。[ラベルとデータのエクスポート](projects/export.md) を参照してください。

</div>

## はじめての方へ — まずはここから

1. [必要な環境とインストール](getting-started/installation.md) — 必要なものと、その準備方法。
2. [アプリの起動](getting-started/launching.md) — ソフトウェアの起動方法。
3. [クイックスタート：最初のラベル付け](getting-started/quick-start.md) — 約 10 分で最初のオブジェクトにラベルを付けます。
4. [インターフェースの概要](getting-started/interface.md) — 画面の各部分をひととおり見ていきます。

!!! tip "このガイドの読み方"
    ページはページ上部でグループに分かれています（**はじめに**、**データの表示**、**ラベル付け** など）。各グループでは、最初は順番にページを読み進めてください。慣れてきたら、上部の検索ボックスを使って必要な機能に直接ジャンプできます。

!!! note "表記についての注意"
    クリックする対象は、たとえば **ファイル → インポート…** のように**太字**で書かれています。押すキーは ++ctrl+z++ のように表示されます。画面上の正確な文言は「かぎ括弧」で書かれています。
