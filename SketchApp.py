import cv2

# Open the webcam
cam = cv2.VideoCapture(0)

while True:
    ret, frame = cam.read()
    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Invert the grayscale image
    inverted = 255 - gray

    # Apply Gaussian blur
    blurred = cv2.GaussianBlur(inverted, (21, 21), 0)

    # Invert the blurred image
    inverted_blurred = 255 - blurred

    # Create the pencil sketch
    sketch = cv2.divide(gray, inverted_blurred, scale=250.0)

    # Show the sketch
    cv2.imshow('Live Sketch', sketch)

    key = cv2.waitKey(1)
    if key == 27:  # ESC key to exit
        break
    elif key == 13:  # Enter key to save
        cv2.imwrite('sketch.png', sketch)
        print('Sketch saved as sketch.png')

# Release resources
cam.release()
cv2.destroyAllWindows()
