import cv2
import os
import tkinter as tk
from tkinter import filedialog, messagebox

# Output directory
OUTPUT_DIR = "outputs/processed_videos"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Function of Video Processing
def process_video():
    file_path = filedialog.askopenfilename(
        title="Select Video",
        filetypes=[("Video Files", "*.mp4 *.avi *.mov")]
    )

    if not file_path:
        return

    cap = cv2.VideoCapture(file_path)
    if not cap.isOpened():
        messagebox.showerror("Error", "Invalid Video File")
        return

    base_name = os.path.splitext(os.path.basename(file_path))[0]

    gray_path = os.path.join(OUTPUT_DIR, f"{base_name}_gray.avi")
    blur_path = os.path.join(OUTPUT_DIR, f"{base_name}_blur.avi")
    edge_path = os.path.join(OUTPUT_DIR, f"{base_name}_edges.avi")

    if os.path.exists(gray_path):
        status_label.config(
            text="Converted video already exists in output folder",
            fg="red"
        )
        cap.release()
        return

    frame_width, frame_height = 640, 480
    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps == 0:
        fps = 25

    fourcc = cv2.VideoWriter_fourcc(*'XVID')

    out_gray = cv2.VideoWriter(gray_path, fourcc, fps, (frame_width, frame_height), False)
    out_blur = cv2.VideoWriter(blur_path, fourcc, fps, (frame_width, frame_height), False)
    out_edges = cv2.VideoWriter(edge_path, fourcc, fps, (frame_width, frame_height), False)

    # this is the code to check video exists or not
    windows = {
        "Original Video": True,
        "Grayscale Video": True,
        "Blurred Video": True,
        "Edge Detection Video": True
    }

    for name in windows:
        cv2.namedWindow(name, cv2.WINDOW_NORMAL)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        resized = cv2.resize(frame, (frame_width, frame_height))
        gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blurred, 50, 150)

        out_gray.write(gray)
        out_blur.write(blurred)
        out_edges.write(edges)

        # closing the clicked window only 
        for name in list(windows.keys()):
            if windows[name]:
                if cv2.getWindowProperty(name, cv2.WND_PROP_VISIBLE) < 1:
                    windows[name] = False

        # Show only active windows
        if windows["Original Video"]:
            cv2.imshow("Original Video", resized)
        if windows["Grayscale Video"]:
            cv2.imshow("Grayscale Video", gray)
        if windows["Blurred Video"]:
            cv2.imshow("Blurred Video", blurred)
        if windows["Edge Detection Video"]:
            cv2.imshow("Edge Detection Video", edges)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    out_gray.release()
    out_blur.release()
    out_edges.release()
    cv2.destroyAllWindows()

    status_label.config(
        text="Congrats! Video preprocessing successfully completed...",
        fg="green"
    )

# GUI Window Function
root = tk.Tk()
root.title("Video Preprocessing Prototype")
root.geometry("420x260")
root.resizable(False, False)

title_label = tk.Label(
    root,
    text="Prototype Phase – Video Preprocessing",
    font=("Arial", 12, "bold")
)
title_label.pack(pady=15)

upload_btn = tk.Button(
    root,
    text="Upload Video",
    font=("Arial", 11),
    width=20,
    command=process_video
)
upload_btn.pack(pady=10)

status_label = tk.Label(
    root,
    text="Please upload the desired video",
    font=("Arial", 10)
)
status_label.pack(pady=20)

root.mainloop()
