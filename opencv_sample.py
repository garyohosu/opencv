import cv2
import numpy as np

# サンプル画像を生成（640x480, BGR）
img = np.zeros((480, 640, 3), dtype=np.uint8)

# 背景グラデーション
for y in range(480):
    img[y, :] = [int(y * 0.5), 50, int(255 - y * 0.5)]

# 図形を描画
cv2.rectangle(img, (50, 50), (590, 430), (255, 255, 0), 3)
cv2.circle(img, (320, 240), 100, (0, 255, 255), -1)
cv2.circle(img, (320, 240), 100, (255, 255, 255), 3)
cv2.line(img, (50, 240), (590, 240), (255, 255, 255), 2)
cv2.line(img, (320, 50), (320, 430), (255, 255, 255), 2)

# テキストを描画
cv2.putText(img, "OpenCV Sample", (150, 40),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 2)
cv2.putText(img, "Press any key to close", (160, 460),
            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 1)

# ウィンドウに表示
cv2.imshow("OpenCV Sample", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
