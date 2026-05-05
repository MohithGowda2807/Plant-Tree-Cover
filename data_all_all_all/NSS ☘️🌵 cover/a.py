import os
import json
import re
import cv2
import pytesseract
import numpy as np

# ===== CONFIG =====
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

master_folder = r"C:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all\NSS ☘️🌵 cover"

# ✅ ONLY THESE FOLDERS WILL BE PROCESSED
VALID_FOLDERS = [
    "Angel_s Trumpet plant",
    "Ashoka tree",
    "Bamboo Grass",
    "Beach Spider Lily",
    "Biryani leaf plant",
    "Bitter Leaf plant",
    "Black Surinam Cherry",
    "Caricature Plant (Graptophyllum pictum",
    "Chenille Plant",
    "Dracaena Victoria plant",
    "false bird-of-paradise",
    "Galangal",
    "Giant Taro plant",
    "King_s Mantle plant",
    "Majesty Palm",
    "Mango tree",
    "mile-a-minute weed",
    "ornamental bamboo",
    "Purple False Eranthemum",
    "Red Banana plant",
    "Red Cardinal_s Guard",
    "Rubber Tree",
    "skunk vine",
    "Star Gooseberry",
    "Tricolor False Eranthemum",
    "White Ginger Lily",
    "Yellow Walking Iris"
]

# ==================

def extract_lat_lon(text):
    lat_match = re.search(r'Lat\s*([0-9.]+)', text, re.IGNORECASE)
    lon_match = re.search(r'Long\s*([0-9.]+)', text, re.IGNORECASE)

    if lat_match and lon_match:
        return float(lat_match.group(1)), float(lon_match.group(1))
    return None, None


def read_image_unicode(path):
    try:
        data = np.fromfile(path, dtype=np.uint8)
        return cv2.imdecode(data, cv2.IMREAD_COLOR)
    except:
        return None


def process_image(path):
    img = read_image_unicode(path)
    if img is None:
        return None, None

    h, w, _ = img.shape

    crop = img[int(h * 0.70):h, 0:w]

    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

    text = pytesseract.image_to_string(gray)

    return extract_lat_lon(text)


def process_folder(folder_path, plant_name, result):
    """
    Recursively process folder (handles nested Inchara folder)
    """
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith((".jpg", ".jpeg", ".png")):
                full_path = os.path.join(root, file)

                lat, lon = process_image(full_path)

                if lat is not None and lon is not None:
                    print(f"✅ {plant_name} | {file} -> {lat}, {lon}")

                    result.append({
                        "plant": plant_name,
                        "image": file,
                        "latitude": lat,
                        "longitude": lon
                    })
                else:
                    print(f"⚠️ {plant_name} | No GPS in {file}")


def main():
    result = []

    for folder in os.listdir(master_folder):
        folder_path = os.path.join(master_folder, folder)

        if not os.path.isdir(folder_path):
            continue

        # 🔥 CASE 1: Normal plant folder
        if folder in VALID_FOLDERS:
            process_folder(folder_path, folder, result)

        # 🔥 CASE 2: Special nested folder
        elif folder == "folder-Inchara and Jaanya":
            for sub in os.listdir(folder_path):
                sub_path = os.path.join(folder_path, sub)

                if not os.path.isdir(sub_path):
                    continue

                # 🔥 HERE plant name = subfolder
                process_folder(sub_path, sub, result)

    output_path = os.path.join(master_folder, "output.json")

    with open(output_path, "w") as f:
        json.dump({"data": result}, f, indent=4)

    print("\n🔥 DONE:", output_path)


if __name__ == "__main__":
    main()