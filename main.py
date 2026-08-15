import subprocess
import sys


def main():
    while True:
        print("\n" + "=" * 45)
        print("       FACE DETECTION & RECOGNITION")
        print("              CodSoft Task 3")
        print("=" * 45)
        print("1. Webcam Face Detection")
        print("2. Image Face Detection")
        print("3. Face Recognition")
        print("4. Exit")
        print("=" * 45)

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            subprocess.run([sys.executable, "app.py"])

        elif choice == "2":
            subprocess.run([sys.executable, "image_detection.py"])

        elif choice == "3":
            subprocess.run([sys.executable, "face_recognition.py"])

        elif choice == "4":
            print("Exiting application...")
            break

        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()