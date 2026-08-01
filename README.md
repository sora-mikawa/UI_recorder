# UI Recorder

Windows上でのマウス・キーボード操作を記録し、あとから自動で再生するシンプルなUI操作記録ツールです。

## Features

* 🖱️ マウス操作の記録
* ⌨️ キーボード操作の記録
* 📸 記録開始時のスクリーンショット保存
* ▶️ 記録した操作の再生
* 🔁 操作の無限ループ再生
* 🖼️ スクリーンショットの確認・ズーム表示

## Requirements

* Windows
* Python 3.13 などのPython 3.x
* PySide6
* PyAutoGUI
* pynput

## Installation

リポジトリをダウンロードまたはCloneした後、必要なライブラリをインストールします。

```bash
pip install -r requirements.txt
```

## Usage

以下のコマンドでアプリを起動します。

```bash
python app.py
```

### 操作の記録

1. 「🎥 記録開始」をクリック
2. マウス・キーボード操作を行う
3. `ESC` キーを押して記録を終了

記録された操作は `events.json` に保存されます。

記録開始時のスクリーンショットは `screenshot_start.png` として保存されます。

### 操作の再生

「▶ 再生開始」をクリックすると、`events.json` に保存された操作を再現します。

「▶∞ 無限再生」をクリックすると、操作を繰り返し再生します。

## Project Structure

```text
UI_recorder/
├── app.py              # メインGUI
├── recorder.py         # マウス・キーボード操作の記録
├── player.py           # 記録した操作の再生
├── requirements.txt    # 必要なPythonライブラリ
├── README.md           # このファイル
└── .gitignore          # Git管理から除外するファイル
```

## Safety

このアプリは、記録したマウス・キーボード操作を実際のPC上で自動的に実行します。

再生中は、意図しない操作やデータ変更が発生する可能性があります。

使用前に、重要なデータがない環境で動作を確認してください。

PyAutoGUIのFailSafe機能により、マウスを画面の隅に移動することで再生を停止できます。

## Notes

現在はWindows環境を主な対象としています。

画面上の座標を利用して操作を再現するため、画面解像度やウィンドウ位置などが記録時と異なる場合、意図した位置で操作できないことがあります。

## License

License not specified yet.
