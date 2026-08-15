import cv2
import os

# Load Haar Cascade face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

image_path = input("Enter the image path: ").strip().strip('"')

if not os.path.exists(image_path):
    print("Error: Image file not found.")
    exit()

image = cv2.imread(image_path)

if image is None:
    print("Error: Could not read the image.")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)
)

for (x, y, w, h) in faces:
    cv2.rectangle(
        image,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

cv2.putText(
    image,
    f"Faces Detected: {len(faces)}",
    (20, 40),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (0, 255, 0),
    2
)

print(f"Faces detected: {len(faces)}")

cv2.imshow("Image Face Detection", image)

print("Press any key in the image window to close.")

cv2.waitKey(0)
cv2.destroyAllWindows()