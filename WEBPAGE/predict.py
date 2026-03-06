import cv2
import os
import numpy as np
from tkinter import filedialog, Tk

# Path to the trainset folder
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
trainset_dir = os.path.join(BASE_DIR, "trainset") 

# Function to calculate the histogram similarity
def calculate_histogram_similarity(image1, image2):
    hist1 = cv2.calcHist([image1], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
    hist2 = cv2.calcHist([image2], [0, 1, 2], None, [8, 8, 8], [0, 256, 0, 256, 0, 256])
    hist1 = cv2.normalize(hist1, hist1).flatten()
    hist2 = cv2.normalize(hist2, hist2).flatten()
    similarity = cv2.compareHist(hist1, hist2, cv2.HISTCMP_CORREL)
    return similarity

# Function to find the best match from the trainset
def find_best_match(sample_image_path):
    sample_image = cv2.imread(sample_image_path)
    sample_image = cv2.resize(sample_image, (300, 300))  # Resize to a standard size

    best_match = None
    best_score = -1
    best_folder = None

    # Loop through each folder in the trainset
    for folder_name in os.listdir(trainset_dir):
        folder_path = os.path.join(trainset_dir, folder_name)

        if os.path.isdir(folder_path):
            # Loop through each image in the folder
            for image_name in os.listdir(folder_path):
                image_path = os.path.join(folder_path, image_name)
                train_image = cv2.imread(image_path)
                train_image = cv2.resize(train_image, (300, 300))  # Resize for comparison

                # Calculate histogram similarity
                similarity = calculate_histogram_similarity(sample_image, train_image)

                # Update best match if similarity is higher
                if similarity > best_score:
                    best_score = similarity
                    best_match = image_name
                    best_folder = folder_name

    return best_folder, best_match, best_score

# Function to let the user upload a sample image using a dialog
def upload_sample_image():
    root = Tk()
    root.withdraw()  # Hide the main Tkinter window
    file_path = filedialog.askopenfilename(title="Select an image", filetypes=[("Image files", "*.jpg;*.jpeg;*.png")])
    return file_path

# Main execution
if __name__ == "__main__":
    print("Please upload a sample image to check for tumor type.")
    sample_image_path = upload_sample_image()
    
    if sample_image_path:
        best_folder, best_match, best_score = find_best_match(sample_image_path)
        if best_folder:
            print(f"The sample image is most similar to an image in the '{best_folder}' folder.")
            print(f"Best match found: {best_match} with similarity score: {best_score:.4f}")
        else:
            print("No matching images found.")
    else:
        print("No image selected.")
