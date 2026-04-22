# OpenCV サンプル集

Python + OpenCV を使ったカメラ・画像処理のサンプルスクリプト集です。

## スクリプト一覧

| ファイル | 内容 |
|---|---|
| `opencv_sample.py` | OpenCV の基本描画（図形・テキスト）デモ |
| `camera_sample.py` | カメラ映像をリアルタイム表示 |
| `face_eye_detector.py` | カメラ映像から顔・目・横顔をリアルタイム検出 |
| `barcode_scanner.py` | カメラ映像から QR コード・1D バーコードをリアルタイム検出 |

## 動作環境

- Python 3.8 以上
- OpenCV 4.x (`opencv-contrib-python` 推奨)

## セットアップ

```bash
pip install opencv-contrib-python numpy
```

> **Note:** `barcode_scanner.py` は `cv2.barcode` モジュールを使用するため、`opencv-python` ではなく `opencv-contrib-python` が必要です。

## 使い方

### OpenCV 基本描画デモ

```bash
python opencv_sample.py
```

グラデーション背景に矩形・円・線・テキストを描画したウィンドウを表示します。任意のキーで閉じます。

### カメラ映像表示

```bash
python camera_sample.py
```

デフォルトカメラ（インデックス 0）の映像をウィンドウに表示します。`q` または `ESC` で終了。

### 顔・目検出

```bash
python face_eye_detector.py
```

Haar Cascade を使って正面顔・横顔・目をリアルタイムで検出し、バウンディングボックスを描画します。`q` または `ESC` で終了。

### バーコード・QR スキャナー

```bash
python barcode_scanner.py
```

カメラ映像から QR コードおよび各種 1D バーコード（EAN、JAN など）をリアルタイムで検出・デコードします。検出結果はコンソールにも出力されます。`q` または `ESC` で終了。

## 終了方法

すべてのカメラ系スクリプトは、ウィンドウにフォーカスがある状態で **`q` キー** または **`ESC` キー** を押すと終了します。
