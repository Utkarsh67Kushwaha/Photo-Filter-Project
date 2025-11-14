# 📸 Photo Filter Application

A simple and user-friendly Python application to apply different aesthetic filters to images using **OpenCV**, **Tkinter**, **PIL**, and **NumPy**.

---

## 🚀 Overview

This project allows users to:

* Select an image
* Apply various filters
* Preview both original and filtered images
* Save the edited result

The interface is built in **Tkinter**, and the filters are applied using **OpenCV**.

---

## 🎨 Filters Included

* **Sketch** – Converts image into a pencil sketch
* **Sepia** – Gives a warm brown vintage effect
* **Vintage** – Soft retro look with blended tones
* **Color Pop** – Highlights colors using grayscale blending
* **Blur** – Smoothens image using Gaussian blur

---

## 🖥 Features

* Clean and simple GUI
* Works with PNG and JPG images
* Real-time preview
* Easy to use dropdown filter selection
* Save filtered output in PNG format

---

## 📦 Requirements

Make sure Python 3 is installed.
Install dependencies using:

```
pip install opencv-python pillow numpy
```

(Tkinter comes preinstalled on Windows.)

---

## ▶️ How to Run

Open the terminal in your project folder and run:

```
python software.py
```

---

## 🧩 How It Works

* User selects an image through a file dialog
* Image is processed using OpenCV functions like:

  * `cv2.cvtColor`
  * `cv2.GaussianBlur`
  * `cv2.transform`
  * `cv2.addWeighted`
* Processed image is displayed using PIL & ImageTk
* User can save the filtered image using `cv2.imwrite`

---

## 🖼 GUI Layout

* Title: **Photo Filter Project**
* Buttons: Select Photo, Apply Filter, Save Output
* Dropdown: Filter selection
* Two preview areas:

  * Left → Original image
  * Right → Filtered image

---

## 💡 Future Improvements

* Add brightness & contrast controls
* Cartoon effect filter
* Add sharpening & noise reduction filters
* Drag-and-drop image support

---

## 👨‍💻 Developed By

**Utkarsh Kushwaha**
*Made using OpenCV, Tkinter, PIL & Python.*
