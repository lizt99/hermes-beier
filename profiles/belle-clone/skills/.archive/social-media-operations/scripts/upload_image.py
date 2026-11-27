#!/usr/bin/env python3
import argparse
import subprocess
import base64
from PIL import Image
import os
import json

def upload_image(filepath):
    print(f"Compressing {filepath}...")
    img = Image.open(filepath)
    img.thumbnail((800, 800), Image.Resampling.LANCZOS)
    temp_path = filepath + ".compressed.jpg"
    img.save(temp_path, "JPEG", quality=80)
    
    with open(temp_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
        
    print("Uploading via mcporter...")
    cmd = [
        "/home/mspbots/.hermes/profiles/belle-clone/home/.npm-global/bin/mcporter", "call",
        "--server", "tencent-docs",
        "--tool", "upload_image",
        "--args", json.dumps({"file_name": os.path.basename(filepath), "image_base64": b64}),
        "--output", "json"
    ]
    
    res = subprocess.run(cmd, capture_output=True, text=True)
    if os.path.exists(temp_path):
        os.remove(temp_path)
        
    if res.returncode != 0:
        print(f"Error: {res.stderr}")
        return None
        
    try:
        out = json.loads(res.stdout)
        if "image_id" in out:
            return out["image_id"]
        else:
            print("Failed to get image_id:", res.stdout)
            return None
    except Exception as e:
        print(f"Failed to parse JSON: {res.stdout}")
        return None

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", help="Image files to upload")
    args = parser.parse_args()
    
    results = {}
    for f in args.files:
        img_id = upload_image(f)
        if img_id:
            results[f] = img_id
            print(f"Success! {f} -> {img_id}")
        else:
            print(f"Failed to upload {f}")
            
    print("\n--- FINAL IMAGE IDs ---")
    print(json.dumps(results, indent=2))
