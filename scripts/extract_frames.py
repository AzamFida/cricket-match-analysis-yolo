import cv2
from pathlib import Path


# Input videos
videos = {
    "train_01": "videos/train_01.mp4",
    "train_02": "videos/train_02.mp4",
    "test_01": "videos/test_01.mp4",
}

# Extract 1 frame every N frames
FRAME_INTERVAL = 10


for video_name, video_path in videos.items():

    output_dir = Path("frames") / video_name
    output_dir.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"Could not open: {video_path}")
        continue

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    print(f"\nProcessing: {video_name}")
    print(f"Total frames: {total_frames}")
    print(f"FPS: {fps}")

    frame_number = 0
    saved_frames = 0

    while True:

        success, frame = cap.read()

        if not success:
            break

        if frame_number % FRAME_INTERVAL == 0:

            output_path = output_dir / f"frame_{saved_frames:05d}.jpg"

            cv2.imwrite(str(output_path), frame)

            saved_frames += 1

        frame_number += 1

    cap.release()

    print(f"Saved frames: {saved_frames}")

print("\nFrame extraction completed.")