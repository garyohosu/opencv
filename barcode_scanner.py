import cv2
import numpy as np

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("カメラを開けませんでした")
    exit(1)

qr_detector = cv2.QRCodeDetector()
barcode_detector = cv2.barcode.BarcodeDetector()

# 検出履歴（同じコードの連続表示を抑制）
last_detected = {}

print("バーコード・QRコード検出中... 'q' または ESC で終了")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    detected_items = []

    # --- QRコード検出 ---
    ok, decoded_list, points_list, _ = qr_detector.detectAndDecodeMulti(frame)
    if ok and decoded_list:
        for data, pts in zip(decoded_list, points_list):
            if not data:
                continue
            pts = pts.astype(int)
            cv2.polylines(frame, [pts], True, (0, 255, 0), 2)
            cx, cy = pts.mean(axis=0).astype(int)
            label = f"QR: {data}"
            cv2.putText(frame, label, (cx - 60, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
            detected_items.append(("QR", data))

    # --- 1Dバーコード検出 ---
    ok, decoded_list, types_list, points_list = barcode_detector.detectAndDecodeWithType(frame)
    if ok and decoded_list:
        for data, btype, pts in zip(decoded_list, types_list, points_list):
            if not data:
                continue
            pts = pts.astype(int)
            cv2.polylines(frame, [pts], True, (255, 100, 0), 2)
            cx, cy = pts.mean(axis=0).astype(int)
            label = f"{btype}: {data}"
            cv2.putText(frame, label, (cx - 60, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 100, 0), 2)
            detected_items.append((btype, data))

    # 新規検出のみコンソール出力
    for kind, data in detected_items:
        key = (kind, data)
        if last_detected.get(key, 0) == 0:
            print(f"[検出] {kind}: {data}")
        last_detected[key] = 30  # 30フレーム間は重複出力しない

    # カウントダウン
    last_detected = {k: v - 1 for k, v in last_detected.items() if v > 1}

    # ガイド表示
    h, w = frame.shape[:2]
    cx, cy = w // 2, h // 2
    size = min(w, h) // 3
    cv2.rectangle(frame, (cx - size, cy - size), (cx + size, cy + size), (200, 200, 200), 1)
    cv2.putText(frame, "Align code to center", (cx - size, cy - size - 8),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
    cv2.putText(frame, "Q/ESC: quit", (10, h - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180, 180, 180), 1)

    cv2.imshow("Barcode / QR Scanner", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()
