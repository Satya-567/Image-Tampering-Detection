from flask import Flask, render_template, request, send_from_directory
from PIL import Image, ImageChops, ImageEnhance
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
STATIC_FOLDER = 'static'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(STATIC_FOLDER, exist_ok=True)

def perform_ela(input_path, output_path, quality=90):
    original = Image.open(input_path).convert('RGB')
    temp_path = os.path.join(UPLOAD_FOLDER, 'temp.jpg')
    original.save(temp_path, 'JPEG', quality=quality)
    compressed = Image.open(temp_path)
    ela_image = ImageChops.difference(original, compressed)

    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    scale = 255.0 / max_diff if max_diff != 0 else 1
    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
    ela_image.save(output_path)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        file = request.files['image']
        input_path = os.path.join(UPLOAD_FOLDER, file.filename)
        output_path = os.path.join(STATIC_FOLDER, 'ela_output.jpg')
        file.save(input_path)
        perform_ela(input_path, output_path)
        return render_template('index.html', ela_image='ela_output.jpg')
    return render_template('index.html', ela_image=None)

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory(STATIC_FOLDER, filename)

if __name__ == '__main__':
    app.run(debug=True)
