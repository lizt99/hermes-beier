---
name: programmatic-image-editing
description: "Workflows for modifying images programmatically via Python (PIL, Tesseract, OpenCV). Covers tasks like text replacement, redaction, and screenshot modification."
---

# Programmatic Image Editing

Use this skill when the user asks to modify an existing image using code, such as replacing text in a screenshot, redacting sensitive information, or creating a composite image.

## Text Replacement Workflow

When asked to replace specific text (e.g., a number or label) in an image (like a screenshot):

1. **Install Dependencies**: You will likely need OCR and image processing libraries.
   ```bash
   sudo apt install tesseract-ocr
   # If CJK (Chinese/Japanese/Korean) fonts are needed for the replacement:
   sudo apt install fonts-noto-cjk fonts-wqy-microhei
   pip install pytesseract pillow numpy
   ```

2. **Locate Target Text**: Use Tesseract to find the bounding box of the text to replace.
   ```python
   import pytesseract
   from PIL import Image
   img = Image.open("path.jpg")
   data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
   # Search data['text'] for the target string to get x, y, w, h (left, top, width, height)
   ```
   *Tip: OCR isn't perfect. When searching the `image_to_data` output, use substring matching (e.g., `"089.65"` instead of `"46,089.65"`) if the full string isn't detected.*

3. **Extract Colors**: Convert the image to a numpy array to sample colors dynamically.
   *   **Background Color**: Sample pixels slightly outside the bounding box (e.g., `y-5, x-5`).
   *   **Text Color**: Find the darkest (or lightest, depending on background) pixel within the bounding box area.

4. **Erase and Redraw**: Use `PIL.ImageDraw` and `PIL.ImageFont`.
   *   **Erase**: Draw a filled rectangle over the bounding box using the sampled background color. Extend the rectangle slightly if needed to clear anti-aliasing artifacts.
   *   **Calculate Layout**: Determine the correct alignment. If the text should be right-aligned, calculate the new width using `font.getbbox(new_text)` and position it at `right_edge - text_width`.
   *   **Draw**: Render the new text using the sampled text color.

## Common Pitfalls

*   **Font Availability**: PIL requires absolute paths to `.ttf` or `.otf` files. Use `fc-list | grep -i <font_type>` in the terminal to find paths to installed fonts.
*   **Vertical Alignment / Offsets**: Tesseract's bounding box `top` often sits slightly above the visual baseline. When drawing text with `ImageFont`, you may need to adjust `y` by a few pixels negatively (e.g., `y - 4`) so it aligns vertically with adjacent original text.
*   **OpenCV vs PIL**: Tesseract uses PIL images natively. If using OpenCV (`cv2`), remember to convert BGR to RGB (`img = img[:, :, ::-1]`) before passing to Tesseract. If you don't need complex transformations, stick to PIL + numpy for simplicity.