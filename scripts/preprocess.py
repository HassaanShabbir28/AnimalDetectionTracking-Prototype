import cv2
import os
import tkinter as tk
from tkinter import filedialog, messagebox

# Output directory
OUTPUT_DIR = "outputs/processed_images"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Function of Image Processing
def process_image():
    file_path = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
    )

    if not file_path:
        return

    image = cv2.imread(file_path)
    if image is None:
        messagebox.showerror("Error", "Invalid Image")
        return

    # Resize Function
    resized = cv2.resize(image, (640, 480))

    # Grayscale Function
    gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

    # Blur Function
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Edge detection Function
    edges = cv2.Canny(blurred, 50, 150)

    # Unique filename based on image name that user uploaded
    base_name = os.path.splitext(os.path.basename(file_path))[0]

    resized_path = os.path.join(OUTPUT_DIR, f"{base_name}_resized.jpg")
    gray_path = os.path.join(OUTPUT_DIR, f"{base_name}_gray.jpg")
    blur_path = os.path.join(OUTPUT_DIR, f"{base_name}_blur.jpg")
    edge_path = os.path.join(OUTPUT_DIR, f"{base_name}_edges.jpg")

    # Check if already exists
    if os.path.exists(resized_path):
        status_label.config(
            text="Converted Images are already exist in output folder",
            fg="red"
        )
        return

    # Save images
    cv2.imwrite(resized_path, resized)
    cv2.imwrite(gray_path, gray)
    cv2.imwrite(blur_path, blurred)
    cv2.imwrite(edge_path, edges)

    # Display images
    cv2.imshow("Original", image)
    cv2.imshow("Resized", resized)
    cv2.imshow("Grayscale", gray)
    cv2.imshow("Blurred", blurred)
    cv2.imshow("Edges", edges)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    status_label.config(
        text="Congrats! Image preprocessing successfully completed...",
        fg="green"
    )

# GUI Window Function
root = tk.Tk()
root.title("Image Preprocessing Prototype")
root.geometry("400x250")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Prototype Phase – Image Preprocessing",
    font=("Arial", 12, "bold")
)
title_label.pack(pady=15)

upload_btn = tk.Button(
    root,
    text="Upload Image",
    font=("Arial", 11),
    width=20,
    command=process_image
)
upload_btn.pack(pady=10)

status_label = tk.Label(
    root,
    text="please Upload the desired Image",
    font=("Arial", 10)
)
status_label.pack(pady=20)

root.mainloop()
