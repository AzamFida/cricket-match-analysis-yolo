import cv2
from pathlib import Path

# --------------------------------------------------
# Configuration
# --------------------------------------------------

VIDEO_PATH = "videos/slip_keeper_01.mp4"

OUTPUT_DIR = Path("hard_examples/slip_keeper_frames")

# Save 1 frame every N frames
FRAME_INTERVAL = 10


# --------------------------------------------------
# Create output folder
# --------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# Open video
# --------------------------------------------------

cap = cv2.VideoCapture(VIDEO_PATH)

if not cap.isOpened():
    print(f"Could not open video: {VIDEO_PATH}")
    exit()


total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
fps = cap.get(cv2.CAP_PROP_FPS)

print("Processing:", VIDEO_PATH)
print("Total frames:", total_frames)
print("FPS:", fps)


# --------------------------------------------------
# Extract frames
# --------------------------------------------------

frame_number = 0
saved_frames = 0

while True:

    success, frame = cap.read()

    if not success:
        break

    # Save every Nth frame
    if frame_number % FRAME_INTERVAL == 0:

        output_path = (
            OUTPUT_DIR /
            f"frame_{saved_frames:05d}.jpg"
        )

        cv2.imwrite(str(output_path), frame)

        saved_frames += 1

    frame_number += 1


# --------------------------------------------------
# Release video
# --------------------------------------------------

cap.release()

print("\nExtraction completed.")
print("Frames saved:", saved_frames)
print("Output folder:", OUTPUT_DIR)