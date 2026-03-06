import os
import cv2
import numpy as np

trainset_dir = "C:/FDSPROJ/trainset"

def find_best_match(sample_image_path):
    sample_image = cv2.imread(sample_image_path)
    sample_image_gray = cv2.cvtColor(sample_image, cv2.COLOR_BGR2GRAY)
    
    best_score = float('inf')
    best_match = None
    best_folder = None

    # Store images of the matched tumor type
    matched_images = []

    for folder_name in os.listdir(trainset_dir):
        folder_path = os.path.join(trainset_dir, folder_name)
        for image_name in os.listdir(folder_path):
            train_image_path = os.path.join(folder_path, image_name)
            train_image = cv2.imread(train_image_path)
            train_image_gray = cv2.cvtColor(train_image, cv2.COLOR_BGR2GRAY)

            # Resize to the same size for comparison
            train_image_gray_resized = cv2.resize(train_image_gray, sample_image_gray.shape[::-1])

            # Calculate the similarity score
            score = cv2.norm(sample_image_gray, train_image_gray_resized, cv2.NORM_L2)
            if score < best_score:
                best_score = score
                best_match = train_image_path
                best_folder = folder_name

    # Get similar images from the best matched folder
    best_folder_path = os.path.join(trainset_dir, best_folder)
    for image_name in os.listdir(best_folder_path):
        image_path = os.path.join(best_folder_path, image_name)
        matched_images.append(image_path)

    return best_folder, best_match, best_score, matched_images[:3]  # Return the top 3 similar images

