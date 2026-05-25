import cv2
from pyzbar.pyzbar import decode
import webbrowser

# Open webcam
cap = cv2.VideoCapture(0)

opened_links = set()

while True:
    success, frame = cap.read()

    # Detect QR codes
    for qr in decode(frame):
        data = qr.data.decode('utf-8')
        points = qr.polygon

        # Draw rectangle
        x, y, w, h = qr.rect
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)

        # Show text
        cv2.putText(frame, data, (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (255, 0, 0), 2)

        print("QR Code:", data)

        # Open link only once
        if data.startswith("http") and data not in opened_links:
            webbrowser.open(data)
            opened_links.add(data)

    # Show camera
    cv2.imshow("QR Scanner", frame)

    # Press Q to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
