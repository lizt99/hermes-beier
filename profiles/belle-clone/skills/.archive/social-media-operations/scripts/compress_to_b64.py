import sys
import base64
from PIL import Image

def compress(filepath, outpath):
    img = Image.open(filepath)
    img.thumbnail((600, 600), Image.Resampling.LANCZOS)
    img.save(filepath + ".jpg", "JPEG", quality=70)
    with open(filepath + ".jpg", "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    with open(outpath, "w") as f:
        f.write(b64)
    print(f"Compressed {filepath} -> length {len(b64)}")

compress(sys.argv[1], sys.argv[2])
