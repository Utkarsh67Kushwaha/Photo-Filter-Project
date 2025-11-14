# Importing necessary libraries
import cv2  # OpenCV for image processing
import tkinter as tk  # Tkinter for GUI interface
from tkinter import filedialog, messagebox, ttk  # Extra tools from tkinter for file browsing and message popups
from PIL import Image, ImageTk  # PIL for handling images in formats Tkinter can understand
import numpy as np  # NumPy for matrix calculations used in filters

# --- Filter Functions ---

# This function turns the image into a pencil sketch style
def apply_sketch(img):
    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # Invert the grayscale image
    inv = 255 - gray
    # Apply Gaussian blur to the inverted image
    blur = cv2.GaussianBlur(inv, (21, 21), 0)
    # Blend grayscale and blurred inverted image
    sketch = cv2.divide(gray, 255 - blur, scale=256.0)
    # Enhance the sketch effect
    sketch = cv2.multiply(sketch, 0.5)  # Adjust the intensity of the sketch
    return cv2.cvtColor(sketch, cv2.COLOR_GRAY2BGR)
# This function applies a sepia (brownish) effect to the image
def apply_sepia(img):
    kernel = np.array([[0.272, 0.534, 0.131],
                       [0.349, 0.686, 0.168],
                       [0.393, 0.769, 0.189]])  # Sepia tone transformation matrix
    sepia = cv2.transform(img, kernel)  # Apply sepia transformation
    return np.clip(sepia, 0, 255).astype(np.uint8)  # Clip pixel values and convert to standard format

# This function makes the image look like a vintage
def apply_vintage(img):
    kernel = np.array([[0.393, 0.769, 0.189],
                       [0.349, 0.686, 0.168],
                       [0.272, 0.534, 0.131]])  # Sepia tone transformation matrix
    vintage = cv2.transform(img, kernel)
    vintage = cv2.addWeighted(vintage, 0.7, img, 0.3, 0)  # Blend with original
    return np.clip(vintage, 0, 255).astype(np.uint8)
# This function makes the image look like a oil Paint
def apply_color_pop(img):

    # Convert to grayscale

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Create a mask where the image is colorful

    mask = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    mask = cv2.bitwise_not(mask)

    # Blend the original image with the mask

    color_pop = cv2.addWeighted(img, 0.7, mask, 0.3, 0)

    return color_pop # Adjust parameters for desired effect

# This function applies a blur effect to the image
def apply_blur(img):
    return cv2.GaussianBlur(img, (15, 15), 0)  # Use Gaussian blur

# Mapping filter names to functions
filter_functions = {
    "Sketch": apply_sketch,
    "Sepia": apply_sepia,
    "Vintage": apply_vintage,
    "Color pop": apply_color_pop,
    "Blur": apply_blur
}

# --- GUI Setup ---

# Create the main application window
app = tk.Tk()
app.title("Photo Filter Project")  # Title on the app window
app.geometry("1200x700")  # Window size
app.configure(bg="white")  # Background color

# Global variables to store image data
selected_image = None
original_cv_img = None
filtered_cv_img = None

# --- Functions for the GUI ---

# Function to let the user select an image
def browse_image():
    global selected_image, original_cv_img
    # Open file browser and get image path
    path = filedialog.askopenfilename(filetypes=[("Image Files", "*.jpg *.jpeg *.png")])
    if path:
        selected_image = path  # Store the selected path
        original_cv_img = cv2.imread(path)  # Read the image using OpenCV
        img_name_label.config(text=f"Selected: {path.split('/')[-1]}")  # Show file name
        show_image(original_cv_img, original_img_label)  # Display image in the GUI

# Function to apply the selected filter
def apply_filter():
    global filtered_cv_img
    if original_cv_img is None:
        messagebox.showerror("Error", "No image selected.")  # Show error if no image selected
        return

    selected_filter = filter_option.get()  # Get selected filter from dropdown
    if selected_filter not in filter_functions:
        messagebox.showerror("Error", "Please select a valid filter.")  # Error if no filter chosen
        return

    # Apply the selected filter
    filtered_cv_img = filter_functions[selected_filter](original_cv_img.copy())
    show_image(filtered_cv_img, filtered_img_label)  # Display the filtered image

# Function to save the filtered image
def save_filtered():
    if filtered_cv_img is None:
        messagebox.showerror("Error", "No filtered image to save.")  # Error if no filtered image yet
        return

    # Ask the user where to save the image
    path = filedialog.asksaveasfilename(defaultextension=".png",
                                        filetypes=[("PNG Image", "*.png")])
    if path:
        cv2.imwrite(path, filtered_cv_img)  # Save the image
        messagebox.showinfo("Success", f"Image saved at:\n{path}")  # Show success message

# Function to convert OpenCV image to Tkinter-compatible image and display it
def show_image(cv_img, label_widget):
    img_rgb = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)  # Convert image from BGR to RGB
    h, w = img_rgb.shape[:2]  # Get image dimensions
    scale = min(350/h, 500/w)  # Resize image to fit the label
    img_resized = cv2.resize(img_rgb, (int(w*scale), int(h*scale)))  # Resize
    img_pil = Image.fromarray(img_resized)  # Convert to PIL Image
    img_tk = ImageTk.PhotoImage(img_pil)  # Convert to ImageTk format for Tkinter
    label_widget.config(image=img_tk)  # Display in label
    label_widget.image = img_tk  # Store reference to prevent garbage collection

# --- GUI Layout ---

# Main title label
title = tk.Label(app, text="Photo Filter Project", font=("Arial", 22, "bold"), bg="white")
title.pack(pady=10)

# Label to show selected image name
img_name_label = tk.Label(app, text="No image selected", font=("Arial", 12), bg="white")
img_name_label.pack()

# Button to browse and select photo
btn_browse = tk.Button(app, text="Select Photo", font=("Arial", 14), bg="#3498db", fg="white", width=20, height=2, command=browse_image)
btn_browse.pack(pady=10)

# Dropdown menu to select a filter
filter_option = ttk.Combobox(app, values=list(filter_functions.keys()), state="readonly", font=("Arial", 12), width=25)
filter_option.set("Choose a Filter")
filter_option.pack(pady=10)

# Frame to hold Apply and Save buttons side by side
btn_frame = tk.Frame(app, bg="white")
btn_frame.pack(pady=10)

# Apply Filter button
btn_apply = tk.Button(btn_frame, text="Apply Filter", font=("Arial", 14), bg="#2ecc71", fg="white", width=15, height=2, command=apply_filter)
btn_apply.pack(side=tk.LEFT, padx=10)

# Save Output button
btn_save = tk.Button(btn_frame, text="Save Output", font=("Arial", 14), bg="#e67e22", fg="white", width=15, height=2, command=save_filtered)
btn_save.pack(side=tk.LEFT, padx=10)

# Frame to hold original and filtered images side by side
image_frame = tk.Frame(app, bg="white")
image_frame.pack(pady=10)

# Left panel for original image
left_frame = tk.Frame(image_frame, bg="white")
left_frame.pack(side=tk.LEFT, padx=20)

# Right panel for filtered image
right_frame = tk.Frame(image_frame, bg="white")
right_frame.pack(side=tk.RIGHT, padx=20)

# Label and image display for original
original_label = tk.Label(left_frame, text="Original Image", font=("Arial", 14), bg="white")
original_label.pack()
original_img_label = tk.Label(left_frame, bg="gray", width=500, height=350)
original_img_label.pack(pady=5)

# Label and image display for filtered output
filtered_label = tk.Label(right_frame, text="Filtered Image", font=("Arial", 14), bg="white")
filtered_label.pack()
filtered_img_label = tk.Label(right_frame, bg="gray", width=500, height=350)
filtered_img_label.pack(pady=5)

# Footer credit label
footer = tk.Label(app, text="Made with OpenCV and Tkinter", font=("Arial", 10), bg="white", fg="gray")
footer.pack(pady=5)

# Start the GUI loop
app.mainloop()