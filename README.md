# 🧠 Brain Tumor Detection and Classification System

A Brain MRI Tumor Detection and Classification System built using Python, TensorFlow, OpenCV, Flask, and Tkinter.

This project provides multiple approaches for detecting and classifying brain tumors from MRI scans, including:

- Deep Learning CNN Model
- Desktop GUI Application
- Flask Web Application
- OpenCV-based Image Similarity Detection

---

## 📌 Features

✅ Brain MRI image classification

✅ Detects four categories:

- Glioma Tumor
- Meningioma Tumor
- Pituitary Tumor
- No Tumor

✅ Interactive Flask Web Application

✅ Desktop GUI using Tkinter

✅ OpenCV-based image similarity matching

✅ CNN training pipeline using TensorFlow/Keras

---

## 🏗️ Project Architecture

```text
User MRI Image
       │
       ▼
 Image Processing
       │
       ▼
Tumor Classification
       │
 ┌─────┴─────────┐
 │               │
 ▼               ▼
Desktop GUI    Flask Web App
```

---

## 📂 Project Structure

```text
BRAINHASTUMOR/
│
├── main.py
├── app.py
├── dataset/
│   ├── Training/
│   └── Testing/
│
├── trainset/
│   ├── GLIOMA/
│   ├── MENINGIOMA/
│   ├── NOTUMOR/
│   └── PITUITARY/
│
├── models/
│   └── brain_tumor_detector.h5
│
├── WEBPAGE/
│   ├── onlineApp.py
│   ├── predict.py
│   ├── templates/
│   └── static/
│
└── sample/
```

---

## 🧠 Dataset

The project uses Brain MRI images classified into four categories.

| Class | Training Images | Testing Images |
|---------|---------|---------|
| Glioma | 1321 | 300 |
| Meningioma | 1339 | 306 |
| Pituitary | 1457 | 300 |
| No Tumor | 1595 | 405 |

Total Dataset Size:

- Training Images: 5712
- Testing Images: 1311

---

## 🤖 CNN Model

The deep learning model is built using TensorFlow and Keras.

### Architecture

- Conv2D (32 filters)
- MaxPooling
- Conv2D (64 filters)
- MaxPooling
- Conv2D (128 filters)
- MaxPooling
- Flatten Layer
- Dense Layer (512 units)
- Dropout (0.5)
- Output Layer

### Training Parameters

| Parameter | Value |
|------------|--------|
| Image Size | 150×150 |
| Optimizer | Adam |
| Learning Rate | 0.001 |
| Epochs | 10 |
| Batch Size | 32 |

---

## 🖥️ Desktop Application

The Tkinter GUI allows users to:

- Upload MRI scans
- Detect tumor type
- View matching reference image
- Display similarity score
- Visualize detected tumor region

Run:

```bash
python app.py
```

---

## 🌐 Flask Web Application

The web application provides:

- MRI image upload
- Real-time tumor prediction
- AJAX-based interface
- Animated UI
- Tumor descriptions and information

Run:

```bash
cd WEBPAGE
python onlineApp.py
```

Open:

```text
http://127.0.0.1:5000
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/shreyhi/Brain_tumor_detection.git
cd Brain_tumor_detection
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 📦 Dependencies

- Python 3.x
- TensorFlow
- Keras
- OpenCV
- Flask
- Pillow
- NumPy
- Matplotlib

---

## 🚀 Future Improvements

- Integrate trained CNN model into web application
- Upgrade model to true 4-class classification
- Deploy on cloud platforms
- Improve prediction accuracy
- Add Grad-CAM visualization
- Support DICOM MRI images
- Create REST API endpoints

---

## 📊 Technologies Used

- Python
- TensorFlow
- Keras
- OpenCV
- Flask
- Tkinter
- NumPy
- Pillow
- Matplotlib

---

## 👨‍💻 Author

**Shrey**

GitHub: https://github.com/shreyhi

---

## ⭐ Acknowledgements

Brain MRI Tumor Dataset contributors and the TensorFlow/OpenCV open-source communities.
