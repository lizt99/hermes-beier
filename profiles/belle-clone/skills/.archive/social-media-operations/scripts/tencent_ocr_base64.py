import subprocess
import base64
import json
import sys
import argparse

def main():
    parser = argparse.ArgumentParser(description="Extract text from an image using Tencent Docs OCR via MCP.")
    parser.add_argument("image_path", help="Absolute path to the image file")
    args = parser.parse_args()

    filepath = args.image_path

    try:
        with open(filepath, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
    except Exception as e:
        print(f"Error reading file: {e}")
        sys.exit(1)

    cmd = [
        "/home/mspbots/.hermes/profiles/belle-clone/home/.npm-global/bin/mcporter", "call",
        "--server", "tencent-docs",
        "--tool", "ocr.extract",
        "--args", json.dumps({"extract_type": "accurate", "image_base64": b64}),
        "--output", "json"
    ]

    res = subprocess.run(cmd, capture_output=True, text=True)

    try:
        data = json.loads(res.stdout)
        # Often texts provides the flat array
        if "texts" in data and len(data["texts"]) > 0:
            for text in data["texts"]:
                print(text)
        elif "text_detections" in data and len(data["text_detections"]) > 0:
            for d in data["text_detections"]:
                print(d.get("text", ""))
        elif "result" in data:
            # Handle possible nested wrapper
            inner = json.loads(data["result"]) if isinstance(data["result"], str) else data["result"]
            if "texts" in inner:
                for text in inner["texts"]:
                    print(text)
            else:
                print(json.dumps(inner, indent=2, ensure_ascii=False))
        else:
            print("DATA:", json.dumps(data, indent=2, ensure_ascii=False))
    except Exception as e:
        print("Failed to parse JSON output.")
        print(f"Error: {e}")
        print("RAW OUTPUT:")
        print(res.stdout)

if __name__ == "__main__":
    main()