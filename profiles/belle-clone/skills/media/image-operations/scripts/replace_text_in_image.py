import pytesseract
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import sys

def replace_text(image_path, target_text, new_text, output_path):
    img = Image.open(image_path)
    data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
    
    # Simple bounding box search
    for i, word in enumerate(data['text']):
        if target_text in word:
            x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
            
            # Extract colors (simplified logic)
            img_arr = np.array(img)
            bg_color = img_arr[max(0, y-5), max(0, x-5)]
            bg_color_tuple = tuple(bg_color)
            
            draw = ImageDraw.Draw(img)
            # Erase
            draw.rectangle([x, y, x+w, y+h], fill=bg_color_tuple)
            
            # Draw new (requires a valid font path, assuming default for now)
            # font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
            draw.text((x, y - 4), new_text, fill=(0,0,0))
            
            img.save(output_path)
            print(f"Replaced text and saved to {output_path}")
            return
            
    print("Target text not found.")

if __name__ == "__main__":
    if len(sys.argv) < 5:
        print("Usage: python replace_text_in_image.py <image_path> <target_text> <new_text> <output_path>")
        sys.exit(1)
    replace_text(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
