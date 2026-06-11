import json
import os
import shutil
import glob
from taxonomy_db import get_taxonomy_info

OUTPUT_JSON_PATH = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all\NSS ☘️🌵 cover\output.json"
FINAL_DOCX_JSON_PATH = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all\NSS ☘️🌵 cover\final_docx_data.json"
BASE_DIR = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all\NSS ☘️🌵 cover"
DEST_IMG_DIR = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\public\images\trees"
JS_OUTPUT_PATH = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\src\data\rvceTrees.js"

# Create destination directory if it doesn't exist
os.makedirs(DEST_IMG_DIR, exist_ok=True)

rvce_trees = []
tree_id = 1

def normalize_name(name):
    name = name.replace('\n', ' ').replace(':', '')
    return ' '.join(name.split()).lower()

def find_image_for_tree(tree_name, provided_img_filename=None):
    """
    Attempts to find an image for the given tree name.
    1. Checks if the provided image filename exists.
    2. If not, checks if a folder exists with the exact tree name and grabs the first image.
    3. If not, searches recursively in plant_images with fuzzy matching.
    4. Returns the destination URL and handles copying.
    """
    # 1. Try provided image
    if provided_img_filename:
        # Check direct path
        src_img_path = os.path.join(BASE_DIR, tree_name, provided_img_filename)
        if not os.path.exists(src_img_path):
            src_img_path = os.path.join(BASE_DIR, provided_img_filename)
            
        if os.path.exists(src_img_path):
            dest_img_path = os.path.join(DEST_IMG_DIR, provided_img_filename)
            shutil.copy2(src_img_path, dest_img_path)
            return f"/images/trees/{provided_img_filename}"
            
    # 2. Try looking in a folder matching the tree name
    potential_folder = os.path.join(BASE_DIR, tree_name)
    if os.path.isdir(potential_folder):
        for ext in ('*.jpg', '*.jpeg', '*.png', '*.JPG', '*.JPEG', '*.PNG'):
            found = glob.glob(os.path.join(potential_folder, ext))
            if found:
                first_img = found[0]
                img_name = os.path.basename(first_img)
                unique_img_name = f"auto_{tree_id}_{img_name}"
                dest_img_path = os.path.join(DEST_IMG_DIR, unique_img_name)
                shutil.copy2(first_img, dest_img_path)
                return f"/images/trees/{unique_img_name}"
                
    # 3. Recursive fuzzy search in plant_images
    plant_images_dir = os.path.join(BASE_DIR, "plant_images")
    if os.path.exists(plant_images_dir):
        norm_tree = normalize_name(tree_name)
        for root, dirs, files in os.walk(plant_images_dir):
            for file in files:
                if file.lower().endswith(('.jpg', '.jpeg', '.png')):
                    norm_file = normalize_name(file)
                    if norm_tree in norm_file:
                        img_path = os.path.join(root, file)
                        unique_img_name = f"auto_{tree_id}_{file}"
                        dest_img_path = os.path.join(DEST_IMG_DIR, unique_img_name)
                        shutil.copy2(img_path, dest_img_path)
                        return f"/images/trees/{unique_img_name}"

    # 4. Fallback
    return "/images/placeholder.png"

import random

# Process the first JSON (output.json)
if os.path.exists(OUTPUT_JSON_PATH):
    with open(OUTPUT_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
        
    tree_list = data.get("data", [])
    for tree_item in tree_list:
        tree_name = tree_item.get("plant")
        if not tree_name:
            continue
            
        db_info = get_taxonomy_info(tree_name)
        img_filename = tree_item.get("image")
        
        image_url = find_image_for_tree(tree_name, img_filename)
        
        lat = tree_item.get("latitude")
        lng = tree_item.get("longitude")
        if lat and lat > 1000: lat = lat / 1000000.0
        if lng and lng > 1000: lng = lng / 1000000.0
        
        # Add micro-jitter (roughly 1-5 meters) so identical points don't stack perfectly
        if lat and lng:
            lat += random.uniform(-0.00005, 0.00005)
            lng += random.uniform(-0.00005, 0.00005)
            
        tree_obj = {
            "id": str(tree_id),
            "name": tree_name,
            "scientificName": db_info.get("scientificName", "Unknown"),
            "commonName": tree_name,
            "medicinalBenefits": db_info.get("benefits", []),
            "taxonomy": db_info.get("taxonomy", {}),
            "specialInfo": db_info.get("specialInfo", ""),
            "lat": lat,
            "lng": lng,
            "count": tree_item.get("count", 1),
            "image": image_url
        }
        rvce_trees.append(tree_obj)
        tree_id += 1

# Process the second JSON (final_docx_data.json)
if os.path.exists(FINAL_DOCX_JSON_PATH):
    with open(FINAL_DOCX_JSON_PATH, "r", encoding="utf-8") as f:
        docx_data = json.load(f)
        
    for doc_name, plant_list in docx_data.items():
        for tree_item in plant_list:
            tree_name = tree_item.get("plant")
            if not tree_name:
                continue
                
            db_info = get_taxonomy_info(tree_name)
            
            # This dataset doesn't have images in the JSON, but maybe in folders
            image_url = find_image_for_tree(tree_name)
            
            lat = tree_item.get("latitude")
            lng = tree_item.get("longitude")
            if lat and lat > 1000: lat = lat / 1000000.0
            if lng and lng > 1000: lng = lng / 1000000.0
            
            # Add micro-jitter
            if lat and lng:
                lat += random.uniform(-0.00005, 0.00005)
                lng += random.uniform(-0.00005, 0.00005)
            
            tree_obj = {
                "id": str(tree_id),
                "name": tree_name,
                "scientificName": db_info.get("scientificName", "Unknown"),
                "commonName": tree_name,
                "medicinalBenefits": db_info.get("benefits", []),
                "taxonomy": db_info.get("taxonomy", {}),
                "specialInfo": db_info.get("specialInfo", ""),
                "lat": lat,
                "lng": lng,
                "count": tree_item.get("count", 1),
                "image": image_url
            }
            rvce_trees.append(tree_obj)
            tree_id += 1

SYNTHETIC_JSON_PATH = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all\NSS ☘️🌵 cover\synthetic_trees.json"

if os.path.exists(SYNTHETIC_JSON_PATH):
    with open(SYNTHETIC_JSON_PATH, "r", encoding="utf-8") as f:
        synthetic_data = json.load(f).get("data", [])
        
    for tree_item in synthetic_data:
        info = tree_item.get("synthetic_info")
        
        tree_obj = {
            "id": f"synth_{tree_id}",
            "name": info.get("plant"),
            "scientificName": info.get("scientificName"),
            "commonName": info.get("plant"),
            "medicinalBenefits": info.get("benefits", []),
            "taxonomy": info.get("taxonomy", {}),
            "specialInfo": info.get("specialInfo", ""),
            "lat": tree_item.get("latitude"),
            "lng": tree_item.get("longitude"),
            "count": tree_item.get("count", 1),
            "image": info.get("image")
        }
        rvce_trees.append(tree_obj)
        tree_id += 1

js_content = "export const rvceTrees = " + json.dumps(rvce_trees, indent=2) + ";\n"

with open(JS_OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(js_content)

print(f"Successfully processed {len(rvce_trees)} trees.")

