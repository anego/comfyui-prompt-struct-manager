# ComfyUI Prompt Struct Manager (PSM)

Stable Diffusion のためのGUI環境「ComfyUI」向けの、プロンプトを構造的に管理するためのカスタムノードです。
プロンプトやネガティブプロンプトをツリー構造（グループ化）で整理し、ドラッグ＆ドロップでの並べ替えや有効/無効の切り替えを直感的に行うことができます。
本プロジェクトは [SD WebUI Prompt Struct Manager](https://github.com/anego/sd-webui-prompt-struct-manager) をComfyUI用に移植したものです。

## 主な機能

*   **構造化管理**: プロンプトをグループ（フォルダ）とアイテム（タグ）の階層構造で管理できます。
*   **直感的な操作**: ドラッグ＆ドロップによる並べ替え、階層移動が可能です。
*   **有効/無効の切り替え**: 各アイテムやグループごとのON/OFFをワンクリック（またはスペースキー）で切り替えられます。
*   **重み調整**: スライダー操作でプロンプトの重みを調整できます。設定からスライダーの表示/非表示（トグル）も可能です。
*   **プロファイル保存 (Profiles)**: プロンプトの有効/無効および重み設定のスナップショットを保存し、ドロップダウンから一括で復元できます。
*   **重複チェック**: 同じプロンプトテキストが重複して有効化された場合にハイライト表示（警告/エラーなどのアクションを設定可能）し、無駄な記述を防ぎます。
*   **カテゴリ内排他選択 (択一モード)**: グループ内のプロンプトをONにした際、自動的に他のプロンプトをOFFにする排他選択をサポート。「Randomize Group」をONにするとグループ枠線が紫色に変化します。
*   **直接反映**: PSM上で構築したプロンプトをワンクリックでComfyUIのノードへ直接反映します。
*   **統合エンコード**: ノード単体でCLIP Text Encodeまでサポートし、直接CONDITIONINGを出力します。
*   **ファイル管理**: プロンプト構成をYAMLファイルとして保存・読み込み・複製・リネームできます。
*   **キーボード操作**: 矢印キーでの移動、F2での編集、Deleteでの削除など、キーボードショートカットに対応しています。

## インストール方法

1.  ComfyUIの `custom_nodes` ディレクトリに移動します。
2.  以下のコマンドでリポジトリをクローンします。
    ```bash
    git clone https://github.com/your-repo/comfyui-prompt-struct-manager.git
    ```
3.  ComfyUIを再起動します。

## 使い方

1. ComfyUIのグラフ上で右クリック等から `advanced/prompt` -> `Prompt Struct Manager` ノードを追加します。
2. ノード上にある `Prompt Struct Manager (PSM)` ボタンをクリックするとUIパネルが開きます。
3. （初回起動時はデータの保存先フォルダを設定するウィザードが表示されます）。
4. ツリーを編集し、「Apply & Close (反映＆閉じる)」ボタンを押して変更をノードに適用します。
5. 出力された `positive_cond` や `negative_cond` を サンプラーの CONDITIONING 入力に接続して生成を実行します。

### キーボードショートカット

*   `↑` `↓`: フォーカスの移動
*   `→`: グループを展開
*   `←`: グループを折りたたみ
*   `Space`: 有効/無効の切り替え
*   `F2`: 編集モード開始
*   `Ctrl + Enter`: 編集モード確定
*   `Delete`: 削除確認
*   `Insert`: 新規アイテム追加 (Shift+Insertでグループ追加)
*   `Shift + F10`: コンテキストメニュー表示
*   `Ctrl + Shift + Enter`: ComfyUIノードへ反映して閉じる (Apply & Close)

## 開発者向けドキュメント

より詳細な仕様については、以下のドキュメントを参照してください。

*   [概要仕様書 (OVERVIEW.md)](doc/OVERVIEW.md)
*   [機能仕様書 (FEATURES.md)](doc/FEATURES.md)
*   [データ構造仕様書 (DATA_STRUCTURE.md)](doc/DATA_STRUCTURE.md)
*   [開発者ガイド (DEVELOPMENT.md)](doc/DEVELOPMENT.md)

## 謝辞 / Credits

本プロジェクトは以下のオープンソースライブラリを使用しています。

*   [Vue.js](https://vuejs.org/) (MIT License)
*   [Vuetify](https://vuetifyjs.com/) (MIT License)
*   [Material Design Icons (@mdi/font)](https://materialdesignicons.com/) (Apache 2.0 License)
*   [Vue.Draggable](https://github.com/SortableJS/Vue.Draggable) (MIT License)
*   [SortableJS](https://github.com/SortableJS/Sortable) (MIT License)
