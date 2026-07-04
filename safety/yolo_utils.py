from ultralytics import YOLO
import cv2
import os

# Load helmet model
model = YOLO("helmet.pt")


def detect_objects(image_path):

    results = model(image_path)

    image = cv2.imread(image_path)

    helmet_detected = False

    for result in results:

        boxes = result.boxes

        for box in boxes:

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            cls = int(box.cls[0])

            label = model.names[cls]

            print("Detected:", label)

            # Draw bounding box
            cv2.rectangle(
                image,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                image,
                label,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

            # Helmet detection
            if label.lower() in ["helmet", "hardhat", "hard_hat"]:
                helmet_detected = True

    output_path = image_path.replace(
        "violations",
        "processed"
    )

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    cv2.imwrite(output_path, image)

    return output_path, helmet_detected