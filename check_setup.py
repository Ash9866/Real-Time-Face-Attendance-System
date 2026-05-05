"""
Check if required directories and files are set up.
Run: python check_setup.py
"""

import os


def check_setup():
    print("Checking Face Attendance System setup")
    print("=" * 50)

    directories = ["models", "dataset", "templates", "static"]

    for directory in directories:
        if os.path.exists(directory):
            print(f"{directory}/ exists")

            test_file = os.path.join(directory, ".test_write")
            try:
                with open(test_file, "w", encoding="utf-8") as handle:
                    handle.write("test")
                os.remove(test_file)
                print("  Write permission OK")
            except OSError:
                print("  No write permission")
        else:
            print(f"Creating {directory}/")
            os.makedirs(directory, exist_ok=True)
            print("  Created")

    print("\n" + "=" * 50)

    model_path = "models/trained_model.yml"
    label_path = "models/label_map.pkl"

    if os.path.exists(model_path):
        size = os.path.getsize(model_path)
        print(f"Model file exists ({size} bytes)")
    else:
        print("No existing model file yet")

    if os.path.exists(label_path):
        print("Label map exists")
    else:
        print("No label map file yet")

    print("\n" + "=" * 50)
    print("Setup check complete")

    try:
        import cv2

        print(f"OpenCV version: {cv2.__version__}")
        cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        if os.path.exists(cascade_path):
            print("Face cascade found")
        else:
            print(f"Face cascade not found at: {cascade_path}")
    except ImportError:
        print("OpenCV not installed")

    print("\n" + "=" * 50)


if __name__ == "__main__":
    check_setup()
