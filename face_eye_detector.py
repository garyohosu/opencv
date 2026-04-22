import cv2

cascade_dir = cv2.data.haarcascades

face_cascade    = cv2.CascadeClassifier(cascade_dir + "haarcascade_frontalface_default.xml")
profile_cascade = cv2.CascadeClassifier(cascade_dir + "haarcascade_profileface.xml")
eye_cascade     = cv2.CascadeClassifier(cascade_dir + "haarcascade_eye_tree_eyeglasses.xml")

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("カメラを開けませんでした")
    exit(1)

print("顔・目 検出中... 'q' または ESC で終了")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.equalizeHist(gray)  # コントラスト補正で検出精度向上

    # 正面顔検出
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
    )

    # 横顔検出（正面で見つからなかった場合も補完）
    profiles = profile_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
    )

    face_count = len(faces) + len(profiles)

    # 正面顔の描画
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 0), 2)
        cv2.putText(frame, "Face", (x, y - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 200, 0), 2)

        # 顔領域内で目を検出
        roi_gray  = gray[y:y + h, x:x + w]
        roi_color = frame[y:y + h, x:x + w]
        eyes = eye_cascade.detectMultiScale(
            roi_gray, scaleFactor=1.1, minNeighbors=10, minSize=(20, 20)
        )
        for (ex, ey, ew, eh) in eyes:
            cx, cy = ex + ew // 2, ey + eh // 2
            cv2.circle(roi_color, (cx, cy), ew // 2, (255, 100, 0), 2)
            cv2.putText(roi_color, "Eye", (ex, ey - 4),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 100, 0), 1)

    # 横顔の描画
    for (x, y, w, h) in profiles:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 200, 255), 2)
        cv2.putText(frame, "Profile", (x, y - 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 200, 255), 2)

    # 検出数を左上に表示
    cv2.putText(frame, f"Faces: {face_count}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
    cv2.putText(frame, "Q/ESC: quit", (10, frame.shape[0] - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (180, 180, 180), 1)

    cv2.imshow("Face & Eye Detector", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()
