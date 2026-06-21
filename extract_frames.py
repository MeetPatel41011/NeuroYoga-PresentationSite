import cv2
import os
import sys

video_path = "temp-app - Comet 2026-04-14 22-43-18.mp4"
if not os.path.exists(video_path):
    print(f"Error: {video_path} not found")
    sys.exit(1)

cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print(f"Error: Could not open {video_path}")
    sys.exit(1)

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
if total_frames <= 0:
    print("Error: Total frames is 0")
    sys.exit(1)

print(f"Total frames: {total_frames}")

# Extract 5 evenly spaced frames
for i in range(5):
    frame_idx = int(i * (total_frames - 1) / 4)
    cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
    ret, frame = cap.read()
    if ret:
        out_path = f"frame_{i}.jpg"
        cv2.imwrite(out_path, frame)
        print(f"Saved {out_path}")
    else:
        print(f"Failed to read frame at index {frame_idx}")

cap.release()
