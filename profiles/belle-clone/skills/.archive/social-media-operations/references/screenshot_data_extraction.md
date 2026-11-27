# Extracting Data from Xiaohongshu Profile Screenshots

When extracting fine numbers (like views and likes) from a Xiaohongshu grid screenshot, standard vision models often fail or hallucinate due to the small text size, image downscaling, and visual clutter.

## Proven Workflow
1. **Slice the Grid:** Crop the image into four quadrants (for a 2x2 grid) to isolate each post. This preserves resolution and focuses the vision model. Use the included `scripts/slice_and_upload.py` to automate the slicing and uploading process.
2. **Upload to tmpfiles.org:** `tmpfiles.org` is a highly reliable, no-auth temporary image host. 
   * Command: `curl -s -F "file=@<path>" https://tmpfiles.org/api/v1/upload`
   * **Crucial:** Transform the returned URL from `tmpfiles.org/xxx` to `tmpfiles.org/dl/xxx` to get the direct raw image file suitable for vision models.
3. **Analyze:** Pass each direct URL to `vision_analyze` with a prompt targeting the specific data: *"Read all text in this image. Look for: 1. View count (bottom left next to eye icon), 2. Title, 3. Date/Time, 4. Like count (next to heart icon)."*

## Pitfalls & Workarounds
* **CLI Argument Limits (`[Errno 7] Argument list too long`):** Passing raw base64 image strings directly via CLI args to MCP tools (e.g., passing `--args` containing base64 to `mcporter`) will fail on large images due to OS `ARG_MAX` limits. Always upload the image to a public URL and pass the URL to vision/OCR tools instead.
* **Unreliable Image Hosts:** `bashupload.com` frequently has expired SSL certificates. `0x0.st` currently has uploads disabled due to spam. Default to `tmpfiles.org` or `litterbox.catbox.moe` (though litterbox occasionally returns 404s depending on format).
