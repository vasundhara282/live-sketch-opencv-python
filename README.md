# 🎨 Live Pencil Sketch using OpenCV

## About the Project

This project is a simple computer vision application built using **Python** and **OpenCV**. It captures live video from the webcam and converts each frame into a pencil sketch effect in real time.

The main idea behind this project is to understand how basic image processing techniques can be combined to create artistic effects. Instead of using machine learning or AI models, this project relies on OpenCV functions such as grayscale conversion, image inversion, Gaussian blur, and image blending to generate the sketch.

The application also allows the user to save the current sketch by pressing the **Enter** key.

---

## Features

* Live webcam capture
* Real-time pencil sketch effect
* Save the current sketch as an image
* Easy to understand and beginner-friendly code
* Built using only OpenCV image processing techniques

---

## Technologies Used

* Python 3
* OpenCV

---

## Project Structure

```text
Live-Pencil-Sketch/
│── sketch.py
│── README.md
```

---

## Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/your-username/live-pencil-sketch.git
```

### Step 2: Move to the project folder

```bash
cd live-pencil-sketch
```

### Step 3: Install the required package

```bash
pip install opencv-python
```

---

## How to Run

Run the following command:

```bash
python sketch.py
```

A window named **"Live Sketch"** will open and display the pencil sketch version of your webcam feed.

---

## Keyboard Controls

| Key       | Action                                  |
| --------- | --------------------------------------- |
| **Enter** | Save the current sketch as `sketch.png` |
| **ESC**   | Close the application                   |

---

# How the Project Works

The application processes each webcam frame using a sequence of image processing operations.

### 1. Capture Video

The webcam continuously captures frames using OpenCV.

```python
cam = cv2.VideoCapture(0)
```

---

### 2. Convert to Grayscale

The captured frame is converted into a grayscale image by removing all color information.

```python
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
```

This makes the image easier to process.

---

### 3. Invert the Image

The grayscale image is inverted to create a negative image.

```python
inverted = 255 - gray
```

---

### 4. Apply Gaussian Blur

A Gaussian Blur is applied to the inverted image.

```python
blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
```

Blurring smooths the image and prepares it for the next step.

---

### 5. Invert the Blurred Image

The blurred image is inverted again.

```python
inverted_blurred = 255 - blurred
```

---

### 6. Generate the Pencil Sketch

The original grayscale image is blended with the inverted blurred image using the `cv2.divide()` function.

```python
sketch = cv2.divide(gray, inverted_blurred, scale=250.0)
```

This operation highlights edges and creates a realistic pencil sketch effect.

---

### 7. Display the Result

The sketch is displayed continuously until the user exits the application.

```python
cv2.imshow("Live Sketch", sketch)
```

---

## Project Workflow

```text
Webcam
   │
   ▼
Capture Frame
   │
   ▼
Convert to Grayscale
   │
   ▼
Invert Image
   │
   ▼
Apply Gaussian Blur
   │
   ▼
Invert Blurred Image
   │
   ▼
Blend Images using cv2.divide()
   │
   ▼
Display Pencil Sketch
```

---

## Learning Outcomes

Through this project, I learned:

* How to access the webcam using OpenCV.
* How image processing techniques work together to create visual effects.
* The importance of grayscale conversion and Gaussian blur in image manipulation.
* How OpenCV functions can be used to build real-time computer vision applications.
* How to capture user input from the keyboard and save processed images.

---

## Future Improvements

Some features that can be added in the future include:

* Multiple sketch styles
* Color pencil sketch mode
* Adjustable sketch intensity
* Record the sketch as a video
* Graphical user interface (GUI)
* Option to save images with timestamps

---

## Conclusion

This project demonstrates how simple image processing operations can transform a live camera feed into a pencil sketch without using complex algorithms or deep learning models. It is a good beginner-friendly project for learning OpenCV and understanding the basics of real-time computer vision.

---

##
