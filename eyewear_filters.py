from pathlib import Path
import cv2

from camera import open_camera, read_frame, release_camera
from face_detection import create_face_landmarker, detect_face
from filter_overlay import overlay_filter


ASSETS_DIR = Path(__file__).resolve().parent / "assets"

sunglasses = cv2.imread(
    str(ASSETS_DIR / "sunglasses.png"),
    cv2.IMREAD_UNCHANGED
)

classic_glasses = cv2.imread(
    str(ASSETS_DIR / "classic_glasses.png"),
    cv2.IMREAD_UNCHANGED
)

modern_glasses = cv2.imread(
    str(ASSETS_DIR / "modern_glasses.png"),
    cv2.IMREAD_UNCHANGED
)


def apply_eyewear(frame, face_data, glasses_image):
    if glasses_image is None:
        return frame

    return overlay_filter(
        frame,
        face_data,
        glasses_image,
        anchor="eyes",
        scale_factor=2.1
    )


def apply_sunglasses(frame, face_data):
    return apply_eyewear(frame, face_data, sunglasses)


def apply_classic_glasses(frame, face_data):
    return apply_eyewear(frame, face_data, classic_glasses)


def apply_modern_glasses(frame, face_data):
    return apply_eyewear(frame, face_data, modern_glasses)


def main():
    filters = {
        ord("1"): apply_sunglasses,
        ord("2"): apply_classic_glasses,
        ord("3"): apply_modern_glasses
    }

    current_filter = apply_sunglasses

    landmarker = create_face_landmarker()
    cap = open_camera()

    try:
        while True:
            frame = read_frame(cap)

            if frame is None:
                break

            face_data = detect_face(frame, landmarker)

            if face_data and face_data.get("detected"):
                output = current_filter(frame, face_data)
            else:
                output = frame.copy()

            cv2.imshow("Virtual Eyewear Filters", output)

            key = cv2.waitKey(1) & 0xFF

            if key in filters:
                current_filter = filters[key]

            elif key == ord("q"):
                break

    finally:
        release_camera(cap)
        landmarker.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("Eyewear program started!")
    main()

from pathlib import Path
import cv2

from camera import open_camera, read_frame, release_camera
from face_detection import create_face_landmarker, detect_face
from filter_overlay import overlay_filter


ASSETS_DIR = Path(__file__).resolve().parent / "assets"

sunglasses = cv2.imread(
    str(ASSETS_DIR / "sunglasses.png"),
    cv2.IMREAD_UNCHANGED
)

classic_glasses = cv2.imread(
    str(ASSETS_DIR / "classic_glasses.png"),
    cv2.IMREAD_UNCHANGED
)

modern_glasses = cv2.imread(
    str(ASSETS_DIR / "modern_glasses.png"),
    cv2.IMREAD_UNCHANGED
)


def apply_eyewear(frame, face_data, glasses_image):
    if glasses_image is None:
        return frame

    return overlay_filter(
        frame,
        face_data,
        glasses_image,
        anchor="eyes",
        scale_factor=2.1
    )


def apply_sunglasses(frame, face_data):
    return apply_eyewear(frame, face_data, sunglasses)


def apply_classic_glasses(frame, face_data):
    return apply_eyewear(frame, face_data, classic_glasses)


def apply_modern_glasses(frame, face_data):
    return apply_eyewear(frame, face_data, modern_glasses)


def main():
    filters = {
        ord("1"): apply_sunglasses,
        ord("2"): apply_classic_glasses,
        ord("3"): apply_modern_glasses
    }

    current_filter = apply_sunglasses

    landmarker = create_face_landmarker()
    cap = open_camera()

    try:
        while True:
            frame = read_frame(cap)

            if frame is None:
                break

            face_data = detect_face(frame, landmarker)

            if face_data and face_data.get("detected"):
                output = current_filter(frame, face_data)
            else:
                output = frame.copy()

            cv2.imshow("Virtual Eyewear Filters", output)

            key = cv2.waitKey(1) & 0xFF

            if key in filters:
                current_filter = filters[key]

            elif key == ord("q"):
                break

    finally:
        release_camera(cap)
        landmarker.close()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    print("Eyewear program started!")
    main()
 