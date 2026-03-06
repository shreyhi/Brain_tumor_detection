import os
import sys
from flask import Flask, render_template, request, jsonify, url_for, send_from_directory
from werkzeug.utils import secure_filename
from predict import find_best_match

app = Flask(__name__)

# Configuration
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Correct paths based on your folder structure
app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
app.config['TRAINSET_FOLDER'] = os.path.join(BASE_DIR, '..', 'trainset')  # trainset is in BRAINHASTUMOR/trainset
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

# Create folder if missing
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# Serve the uploads and trainset images directly from their absolute paths
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/trainset/<folder>/<filename>')
def trainset_file(folder, filename):
    return send_from_directory(os.path.join(app.config['TRAINSET_FOLDER'], folder), filename)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in the request'}), 400
    file = request.files['file']
    if file.filename == '' or not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file extension'}), 400

    filename = secure_filename(file.filename)
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(file_path)

    # Run prediction and get folder name (tumor type), image name, and score
    folder_name, match_image, score = find_best_match(file_path)
    score = round(score * 100, 2)  # Adjust score to a percentage

    # Paths to display on the webpage
    uploaded_image_url = url_for('uploaded_file', filename=filename)
    detected_image_url = url_for('trainset_file', folder=folder_name, filename=match_image)

    return jsonify({
        'folder_name': folder_name,
        'score': score,
        'uploaded_image': uploaded_image_url,
        'detected_image': detected_image_url
    })

if __name__ == '__main__':
    sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
    app.run(debug=True)
