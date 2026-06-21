import cv2
import os
import glob

vids = glob.glob("src/suggestions/*.mp4")
print("Found videos:", vids)

for v in vids:
    if "MAI" in v:
        prefix = "mai"
    else:
        prefix = "curr"
    
    cap = cv2.VideoCapture(v)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"{prefix} total frames: {total_frames}")
    
    for i in range(6):
        pct = 0.2 + (i / 5.0) * 0.6
        frame_idx = int(total_frames * pct)
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_idx)
        ret, frame = cap.read()
        if ret:
            cv2.imwrite(f"{prefix}_{i}.jpg", frame)
    cap.release()
