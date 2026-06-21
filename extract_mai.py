import cv2
import glob

files = glob.glob("src/suggestions/*MAI*.mp4")
if not files:
    print("No MAI video found.")
    exit()

path = files[0]
cap = cv2.VideoCapture(path)
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"Total frames: {total_frames}")

for i in range(15):
    pct = i / 14.0
    frame_idx = int((total_frames - 1) * pct)
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
    ret, frame = cap.read()
    if ret:
        cv2.imwrite(f"mai_detailed_{i}.jpg", frame)
cap.release()

