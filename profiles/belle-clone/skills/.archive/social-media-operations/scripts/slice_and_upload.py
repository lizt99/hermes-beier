import sys, os, json, subprocess
from PIL import Image

def upload_to_tmpfiles(filepath):
    cmd = f'curl -s -F "file=@{filepath}" https://tmpfiles.org/api/v1/upload'
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    try:
        url = json.loads(res.stdout)["data"]["url"]
        # Convert to direct link for vision models
        return url.replace("tmpfiles.org/", "tmpfiles.org/dl/")
    except Exception as e:
        print(f"Upload failed for {filepath}: {res.stdout}", file=sys.stderr)
        return None

if len(sys.argv) < 2:
    print("Usage: python slice_and_upload.py <image_path>")
    sys.exit(1)
    
filepath = sys.argv[1]
try:
    img = Image.open(filepath)
except Exception as e:
    print(f"Failed to open image: {e}")
    sys.exit(1)
    
w, h = img.size

# Typical Xiaohongshu profile grid: skip top 15% header, bottom 8% nav
top = int(h * 0.15)
bottom = int(h * 0.92)
mid_x = w // 2
mid_y = top + (bottom - top) // 2

crops = [
    ("Top-Left", (0, top, mid_x, mid_y)),
    ("Top-Right", (mid_x, top, w, mid_y)),
    ("Bottom-Left", (0, mid_y, mid_x, bottom)),
    ("Bottom-Right", (mid_x, mid_y, w, bottom))
]

for name, box in crops:
    c = img.crop(box)
    temp_path = f"{filepath}_crop_{name}.jpg"
    c.save(temp_path, "JPEG")
    url = upload_to_tmpfiles(temp_path)
    if url:
        print(f"{name}: {url}")
    os.remove(temp_path)
