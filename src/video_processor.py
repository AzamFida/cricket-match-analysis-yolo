import cv2
import os
import tempfile
from collections import Counter


def draw_prediction_panel(
    frame,
    class_counts,
    panel_width=300
):

    frame_height, frame_width = frame.shape[:2]

    canvas = cv2.copyMakeBorder(
        frame,
        0,
        0,
        0,
        panel_width,
        cv2.BORDER_CONSTANT,
        value=(30, 30, 30)
    )

    panel_x = frame_width

    cv2.putText(
        canvas,
        "PREDICTIONS",
        (panel_x + 20, 45),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        (255, 255, 255),
        2,
        cv2.LINE_AA
    )

    cv2.line(
        canvas,
        (panel_x + 15, 65),
        (panel_x + panel_width - 15, 65),
        (150, 150, 150),
        1
    )

    y_position = 105

    if not class_counts:

        cv2.putText(
            canvas,
            "No objects detected",
            (panel_x + 20, y_position),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (220, 220, 220),
            1,
            cv2.LINE_AA
        )

    else:

        for class_name, count in class_counts.items():

            cv2.putText(
                canvas,
                f"{class_name}: {count}",
                (panel_x + 20, y_position),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                2,
                cv2.LINE_AA
            )

            y_position += 40

    return canvas


def process_video(
    uploaded_video,
    model,
    confidence
):

    # Save uploaded video temporarily
    suffix = os.path.splitext(
        uploaded_video.name
    )[1]

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=suffix
    ) as temp:

        temp.write(
            uploaded_video.read()
        )

        input_path = temp.name

    # Output directory
    output_dir = os.path.join(
        "runs",
        "detect",
        "predict"
    )

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    output_path = os.path.join(
        output_dir,
        "cricket_analysis.mp4"
    )

    # Open video
    cap = cv2.VideoCapture(
        input_path
    )

    width = int(
        cap.get(cv2.CAP_PROP_FRAME_WIDTH)
    )

    height = int(
        cap.get(cv2.CAP_PROP_FRAME_HEIGHT)
    )

    fps = cap.get(
        cv2.CAP_PROP_FPS
    )

    if fps <= 0:
        fps = 30

    total_frames = int(
        cap.get(cv2.CAP_PROP_FRAME_COUNT)
    )

    panel_width = 300

    output_width = (
        width + panel_width
    )

    fourcc = cv2.VideoWriter_fourcc(
        *"mp4v"
    )

    out = cv2.VideoWriter(
        output_path,
        fourcc,
        fps,
        (output_width, height)
    )

    total_class_counts = Counter()

    frame_count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        results = model.predict(
            frame,
            conf=confidence,
            verbose=False
        )

        result = results[0]

        annotated_frame = result.plot()

        current_class_counts = Counter()

        if result.boxes is not None:

            for class_id in result.boxes.cls:

                class_id = int(
                    class_id.item()
                )

                class_name = model.names[
                    class_id
                ]

                current_class_counts[
                    class_name
                ] += 1

                total_class_counts[
                    class_name
                ] += 1

        final_frame = draw_prediction_panel(
            annotated_frame,
            current_class_counts
        )

        out.write(final_frame)

        frame_count += 1

    cap.release()
    out.release()

    os.remove(input_path)

    return (
        output_path,
        total_class_counts
    )