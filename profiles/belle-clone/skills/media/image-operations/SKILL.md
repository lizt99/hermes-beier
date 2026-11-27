---
name: image-operations
description: "Umbrella skill for image-related tasks, including text-to-image API fallbacks and programmatic image editing via Python."
category: media
---

# Image Operations

This is the umbrella skill for image-related tasks, combining both image generation fallbacks and programmatic editing workflows.

## 1. Text-to-Image Generation Fallbacks
When the default `image_generate` tool or other image capabilities fail (usually due to a missing `FAL_KEY` or environment variables), follow these fallback procedures rather than repeatedly attempting broken external APIs.

### Pitfalls (Do Not Use These)
- **Do NOT use `image.pollinations.ai` as a free fallback:** Unauthenticated programmatic requests (via `curl` or Python `urllib`/`requests`) now return `HTTP 402: Payment Required`. It is no longer a viable zero-config fallback.
- **Do NOT attempt unauthenticated Unsplash API calls:** Searching for placeholder images via `api.unsplash.com` without a valid `client_id` will fail with an invalid token error.
- **Do NOT waste time searching for free programmatic image APIs:** Most are highly rate-limited, require registration, or have been discontinued.

### The Standard Fallback Workflow (Manual Delegation)
If the system lacks API keys and the user cannot provide them, **pivot immediately to manual delegation**:
1. **Acknowledge the limitation:** Explain clearly that the internal drawing tools lack the necessary API keys (e.g., "小画笔没墨了").
2. **Draft a ready-to-use Prompt:** Write a highly detailed, ready-to-copy prompt in the user's native language (e.g., Chinese).
3. **Recommend Local/Free Tools:** Instruct the user to paste the prompt into accessible, free, consumer-facing AI tools (e.g., Doubao 豆包, Tongyi Qianwen 通义千问, Kimi, or Midjourney).

### Prompt Crafting Guidelines for AI Assets
When writing the manual prompt for the user, ensure it is highly structured:
- **Subject & Composition:** Clearly describe the main entity, clothing, and posture.
- **Background:** Specify the background (e.g., "干净的纯色暖色渐变背景" for avatars to ensure high legibility at small sizes).
- **Style Specification:** Define the visual style explicitly (e.g., "高质量3D卡通质感", "现代扁平插画风", "类似泡泡玛特的精致盲盒风格").
- **Compliance & Negative Constraints:** Explicitly state what MUST NOT be generated. For regulated industries (like matchmaking or medical), strictly exclude compliance-banned visuals or text (e.g., "画面里绝对不能出现文字", "绝对不能出现结婚证").

## 2. Programmatic Image Editing
Use this skill when the user asks to modify an existing image using code, such as replacing text in a screenshot, redacting sensitive information, or creating a composite image.

### Text Replacement Workflow
When asked to replace specific text (e.g., a number or label) in an image (like a screenshot):

1. **Install Dependencies**: You will likely need OCR and image processing libraries.
   ```bash
   sudo apt install tesseract-ocr
   # If CJK (Chinese/Japanese/Korean) fonts are needed for the replacement:
   sudo apt install fonts-noto-cjk fonts-wqy-microhei
   pip install pytesseract pillow numpy
   ```

2. **Locate Target Text & Edit**: Use Tesseract to find the bounding box of the text to replace, extract colors, and redraw.
   *See the reusable script at `scripts/replace_text_in_image.py` for a working template.*

### Common Pitfalls
*   **Font Availability**: PIL requires absolute paths to `.ttf` or `.otf` files. Use `fc-list | grep -i <font_type>` in the terminal to find paths to installed fonts.
*   **Vertical Alignment / Offsets**: Tesseract's bounding box `top` often sits slightly above the visual baseline. When drawing text with `ImageFont`, you may need to adjust `y` by a few pixels negatively (e.g., `y - 4`) so it aligns vertically with adjacent original text.
*   **OpenCV vs PIL**: Tesseract uses PIL images natively. If using OpenCV (`cv2`), remember to convert BGR to RGB (`img = img[:, :, ::-1]`) before passing to Tesseract. If you don't need complex transformations, stick to PIL + numpy for simplicity.