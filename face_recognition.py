import cv2
import os

# Face detector
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Folder containing known faces
known_faces_folder = "known_faces"

if not os.path.exists(known_faces_folder):
    os.makedirs(known_faces_folder)

# Load known faces
known_faces = {}

for filename in os.listdir(known_faces_folder):
    image_path = os.path.join(known_faces_folder, filename)

    image = cv2.imread(image_path)

    if image is None:
        continue

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    if len(faces) > 0:
        known_faces[filename] = gray
        print(f"Loaded: {filename}")

print(f"Known faces loaded: {len(known_faces)}")

# Start webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit()

print("Recognition system started.")
print("Press 'q' to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    for (x, y, w, h) in faces:

        face = gray[y:y + h, x:x + w]

        name = "Unknown"

        # Compare with known face images
        for filename, known_image in known_faces.items():

            known_faces_detected = face_cascade.detectMultiScale(
                known_image,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )

            if len(known_faces_detected) == 0:
                continue

            kx, ky, kw, kh = known_faces_detected[0]

            known_face = known_image[
                ky:ky + kh,
                kx:kx + kw
            ]

            try:
                face_resized = cv2.resize(face, (100, 100))
                known_resized = cv2.resize(known_face, (100, 100))

                difference = cv2.absdiff(
                    face_resized,
                    known_resized
                )

                score = difference.mean()

                if score < 45:
                    name = os.path.splitext(filename)[0]
                    break

            except cv2.error:
                continue

        # Draw result
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            name,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    cv2.imshow("Face Recognition - CodSoft Task 3", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()