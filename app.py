from flask import Flask, request, jsonify
import base64
from PIL import Image
import io

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    file = request.files['image']
    filename = file.filename.lower()

    # Mock logic: tampered if 'tampered' in filename
    result = "Tampered" if "tampered" in filename else "Authentic"

    # Convert image to base64 to simulate heatmap (just reusing input image here)
    image = Image.open(file.stream)
    buf = io.BytesIO()
    image.save(buf, format="JPEG")
    base64_img = base64.b64encode(buf.getvalue()).decode('utf-8')

    return jsonify({
        "result": result,
        "heatmap": base64_img if result == "Tampered" else None
    })

if __name__ == "__main__":
    app.run(debug=True)
