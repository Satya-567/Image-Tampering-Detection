from PIL import Image, ImageChops, ImageEnhance
from google.colab import files
import matplotlib.pyplot as plt
import os

# Step 1: Upload image
uploaded = files.upload()

# Step 2: Perform ELA on the uploaded image
def perform_ela(image_path, quality=90):
    original = Image.open(image_path).convert('RGB')

    # Save it at a lower quality
    temp_path = "temp_ela.jpg"
    original.save(temp_path, 'JPEG', quality=quality)

    # Reload and compute difference
    compressed = Image.open(temp_path)
    ela_image = ImageChops.difference(original, compressed)

    # Enhance brightness to make changes visible
    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    scale = 255.0 / max_diff if max_diff != 0 else 1
    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)

    return original, ela_image

# Step 3: Display the result
for filename in uploaded.keys():
    original_img, ela_img = perform_ela(filename)

    plt.figure(figsize=(12, 6))

    plt.subplot(1, 2, 1)
    plt.imshow(original_img)
    plt.title("Original Image")
    plt.axis('off')

    plt.subplot(1, 2, 2)
    plt.imshow(ela_img)
    plt.title("ELA Image")
    plt.axis('off')

    plt.tight_layout()
    plt.show()



from sklearn.metrics import precision_score, accuracy_score, f1_score

# Example lists (replace these with your actual values)
y_true = [1, 0, 1, 1, 0]  # Ground truth labels
y_pred = [1, 0, 0, 1, 0]  # Predicted labels from ELA logic

# Compute metrics
precision = precision_score(y_true, y_pred)
accuracy = accuracy_score(y_true, y_pred)
f1 = f1_score(y_true, y_pred)

print(f"Precision: {precision:.2f}")
print(f"Accuracy: {accuracy:.2f}")
print(f"F1 Score: {f1:.2f}")