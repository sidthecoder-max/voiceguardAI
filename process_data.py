import os
import cv2

input_dir = "data/raw"
output_dir = "data/processed"

os.makedirs(output_dir, exist_ok=True)

if not os.path.isdir(input_dir):
    print(f"Input directory '{input_dir}' not found. Create it and add images, or change `input_dir`.")
    raise SystemExit(1)

for file in os.listdir(input_dir):
    if file.lower().endswith((".png", ".jpg", ".jpeg")):
        img_path = os.path.join(input_dir, file)
        img = cv2.imread(img_path)

        if img is None:
            continue  # skip corrupted images

        img = cv2.resize(img, (224, 224))
        cv2.imwrite(os.path.join(output_dir, file), img)

print("Data processing completed successfully")
