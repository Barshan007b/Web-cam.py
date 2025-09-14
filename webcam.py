import cv2

def webcam_app():
    # Open webcam (0 = default camera)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("❌ Error: Could not access the webcam.")
        return

    print("📸 Press 's' to save a snapshot, 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame.")
            break

        # Show the live webcam feed
        cv2.imshow("Webcam Feed", frame)

        # Wait for key press
        key = cv2.waitKey(1)

        if key == ord('s'):
            # Save snapshot
            cv2.imwrite("snapshot.png", frame)
            print("✅ Snapshot saved as snapshot.png")

        elif key == ord('q'):
            # Quit the app
            print("👋 Exiting Webcam App.")
            break

    # Release resources
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    webcam_app()

