import os
import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, ttk
from PIL import Image, ImageTk
import threading

# --- Path setup ---
trainset_dir = os.path.join(os.getcwd(), "trainset")

# --- Find best match ---
def find_best_match(sample_image_path):
    sample_image = cv2.imread(sample_image_path)
    sample_image_gray = cv2.cvtColor(sample_image, cv2.COLOR_BGR2GRAY)
    
    best_score = float('inf')
    best_match = None
    best_folder = None
    
    for folder_name in os.listdir(trainset_dir):
        folder_path = os.path.join(trainset_dir, folder_name)
        for image_name in os.listdir(folder_path):
            train_image_path = os.path.join(folder_path, image_name)
            train_image = cv2.imread(train_image_path)
            train_image_gray = cv2.cvtColor(train_image, cv2.COLOR_BGR2GRAY)
            
            # Resize for comparison
            train_image_gray_resized = cv2.resize(train_image_gray, sample_image_gray.shape[::-1])
            
            score = cv2.norm(sample_image_gray, train_image_gray_resized, cv2.NORM_L2)
            if score < best_score:
                best_score = score
                best_match = train_image_path
                best_folder = folder_name
    
    return best_folder, best_match, best_score


# --- Draw circle around white regions ---
def draw_circle_on_largest_white_region(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if contours:
        largest_contour = max(contours, key=cv2.contourArea)
        M = cv2.moments(largest_contour)
        if M["m00"] != 0:
            cX = int(M["m10"] / M["m00"])
            cY = int(M["m01"] / M["m00"])
            cv2.circle(image, (cX, cY), 50, (0, 255, 0), 3)
    return image


# --- Display results in the GUI ---
def display_images_in_gui(sample_image_path, match_image_path, score):
    sample_image = cv2.imread(sample_image_path)
    match_image = cv2.imread(match_image_path)

    sample_image = draw_circle_on_largest_white_region(sample_image)
    match_image = draw_circle_on_largest_white_region(match_image)

    # Convert BGR to RGB for Tkinter display
    sample_image_rgb = cv2.cvtColor(sample_image, cv2.COLOR_BGR2RGB)
    match_image_rgb = cv2.cvtColor(match_image, cv2.COLOR_BGR2RGB)

    # Convert to PIL Images
    sample_img = ImageTk.PhotoImage(Image.fromarray(sample_image_rgb))
    match_img = ImageTk.PhotoImage(Image.fromarray(match_image_rgb))

    # Display in GUI
    sample_label.config(image=sample_img)
    sample_label.image = sample_img
    match_label.config(image=match_img)
    match_label.image = match_img

    result_text.set(f"Best match: {os.path.basename(match_image_path)}\n"
                    f"Folder: {os.path.basename(os.path.dirname(match_image_path))}\n"
                    f"Similarity Score: {100 - int(score)}%")


# --- Image upload ---
def upload_image():
    file_path = filedialog.askopenfilename(title="Select MRI Image", filetypes=[("Image Files", "*.jpg *.png *.jpeg")])
    if file_path:
        loading_bar.pack(pady=10)
        loading_bar.start()
        root.update_idletasks()

        threading.Thread(target=process_image, args=(file_path,), daemon=True).start()


# --- Process Image ---
def process_image(file_path):
    try:
        folder_name, match_image, score = find_best_match(file_path)
        root.after(0, display_images_in_gui, file_path, match_image, score)
    finally:
        loading_bar.stop()
        loading_bar.pack_forget()


# --- GUI Setup ---
root = tk.Tk()
root.title("Brain Tumor Detection")
root.state("zoomed")  # full screen on Windows

# Background
background_image = Image.open(r"C:\Users\shrey\OneDrive\Desktop\ai\BRAINHASTUMOR\brain2.jpg")
background_image = background_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()), Image.LANCZOS)
background_img = ImageTk.PhotoImage(background_image)
bg_label = tk.Label(root, image=background_img)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Widgets
result_text = tk.StringVar()
result_label = tk.Label(root, textvariable=result_text, bg="lightgray", font=("Arial", 14))
result_label.pack(pady=10)

upload_button = tk.Button(root, text="Upload Image", command=upload_image, bg="yellow", font=("Arial", 14), borderwidth=2, relief="solid")
upload_button.pack(pady=10)

loading_bar = ttk.Progressbar(root, length=200, mode='indeterminate')

# Image placeholders
sample_label = tk.Label(root, bg="white")
sample_label.pack(side="left", padx=20, pady=20)

match_label = tk.Label(root, bg="white")
match_label.pack(side="right", padx=20, pady=20)

root.mainloop()
