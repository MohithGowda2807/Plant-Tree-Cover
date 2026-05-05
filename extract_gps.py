import os
import exifread
import json

def get_gps_from_tags(tags):
    if 'GPS GPSLatitude' not in tags or 'GPS GPSLongitude' not in tags:
        return None, None
    
    lat_tag = tags['GPS GPSLatitude']
    lat_ref = tags['GPS GPSLatitudeRef'].values
    lon_tag = tags['GPS GPSLongitude']
    lon_ref = tags['GPS GPSLongitudeRef'].values

    def convert_to_degrees(value):
        d = float(value.values[0].num) / float(value.values[0].den)
        m = float(value.values[1].num) / float(value.values[1].den)
        s = float(value.values[2].num) / float(value.values[2].den)
        return d + (m / 60.0) + (s / 3600.0)

    try:
        lat = convert_to_degrees(lat_tag)
        if lat_ref != 'N':
            lat = -lat

        lon = convert_to_degrees(lon_tag)
        if lon_ref != 'E':
            lon = -lon
        return lat, lon
    except Exception as e:
        return None, None

base_dir = r"c:\Users\mohit\RVCE\4th sem\Tree-Count\data_all_all_all"
results = []
no_gps = 0

for root, dirs, files in os.walk(base_dir):
    for file in files:
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            filepath = os.path.join(root, file)
            with open(filepath, 'rb') as f:
                tags = exifread.process_file(f, details=False)
                lat, lon = get_gps_from_tags(tags)
                
                rel_path = os.path.relpath(filepath, base_dir)
                parts = rel_path.split(os.sep)
                tree_name = parts[-2] if len(parts) > 1 else "Unknown"
                
                if lat and lon:
                    results.append({
                        "id": str(len(results) + 1),
                        "name": tree_name,
                        "lat": lat,
                        "lng": lon,
                        "imagePath": filepath
                    })
                else:
                    no_gps += 1
                    # Append it anyway with a None lat/lon so we know it exists
                    results.append({
                        "id": str(len(results) + 1),
                        "name": tree_name,
                        "lat": None,
                        "lng": None,
                        "imagePath": filepath
                    })

with open('extracted_trees.json', 'w') as f:
    json.dump(results, f, indent=2)
print(f"Extracted {len([r for r in results if r['lat'] is not None])} trees with GPS data.")
print(f"Total images processed: {len(results)}")
print(f"Images without GPS: {no_gps}")
