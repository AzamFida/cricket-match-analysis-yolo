from ultralytics import YOLO

model = YOLO("models/yolo-05.pt")

results = model.predict(
    source="videos/test_2.mp4",
    save=True,
    conf=0.50
)