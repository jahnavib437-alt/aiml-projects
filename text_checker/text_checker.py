import cv2
import pytesseract
from matplotlib import pyplot as plt

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
image = cv2.imread("sample-image.png")

# Convert BGR to RGB
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Extract text
text = pytesseract.image_to_string(image_rgb)

print("Extracted Text:")
print(text)

# Draw boxes
data = pytesseract.image_to_data(image_rgb, output_type=pytesseract.Output.DICT)

n_boxes = len(data['text'])

for i in range(n_boxes):

    x = data['left'][i]
    y = data['top'][i]
    w = data['width'][i]
    h = data['height'][i]

    cv2.rectangle(image_rgb, (x, y), (x+w, y+h), (255,0,0), 2)

# Show image
plt.figure(figsize=(10,6))
plt.imshow(image_rgb)
plt.axis("off")
plt.show()

