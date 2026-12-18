import os
import json
import shutil

"""
Organizes the master SCUBA gear list into seperate brand directories, and generates an directory for
easy lookup.
"""

SCUBA_GEAR_JSON = os.path.join(os.path.dirname(__file__), 'scuba-gear.json')
BRAND_DIRECTORY = os.path.join(os.path.dirname(__file__), 'brand-directory')


scuba_gear = []
brand_files = []
brand_directory = b""

def load_scuba_gear():
    global scuba_gear
    with open(SCUBA_GEAR_JSON, 'r') as f:
        scuba_gear = json.load(f)

def format_brand_directory(brand_slug):
    if os.path.exists(brand_slug):
        shutil.rmtree(brand_slug)
    os.makedirs(brand_slug)

def organize_by_brand():
    global brand_directory
    for item in scuba_gear:
        brand_slug = item.get('brand_slug')
        if brand_slug not in brand_files:
            format_brand_directory(brand_slug)
            brand_files.append(brand_slug)
        with open(os.path.join(brand_slug, 'scuba-gear.json'), 'a') as f:
            json.dump(item, f, indent=4)
            f.write('\n')
        brand_directory += b"%s:%s\n" % (brand_slug.encode(), item.get('name').encode())

def generate_brand_directories():
    with open(os.path.join(BRAND_DIRECTORY), 'wb') as f:
        f.write(brand_directory)

if __name__ == '__main__':
    load_scuba_gear()
    print(scuba_gear)
    organize_by_brand()
    generate_brand_directories()
