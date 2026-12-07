"""Produce source-located PDF text or a bounded drawing view."""

import base64
import io
import json
import math
import sys
import warnings
from contextlib import closing

from PIL import Image, ImageOps
from pypdf import PdfReader
import pypdfium2 as pdfium

MAX_EDGE = 1600
MAX_VISUAL_BYTES = 256 * 1024
MAX_TEXT = 12_000
Image.MAX_IMAGE_PIXELS = 40_000_000


def inspect(payload: dict) -> dict:
  raw = base64.b64decode(payload["file"], validate=True)
  page_number = payload.get("page", 1)
  mode = payload["mode"]
  crop = payload.get("box", [0, 0, 1, 1])
  if (not isinstance(page_number, int) or page_number < 1 or
      (mode == "detail" and "box" not in payload) or
      (mode != "detail" and "box" in payload)):
    raise ValueError("Use a one-based page number and a box only for detail views")
  x0, y0, x1, y1 = crop
  if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
    raise ValueError("Use an ordered normalized box [left, top, right, bottom]")
  pdf = payload["path"].lower().endswith(".pdf")
  result = {"source": payload["path"], "page": page_number}
  if mode == "text":
    if not pdf:
      raise ValueError("Native text is available for PDFs. Use an image view for drawings.")
    reader = PdfReader(io.BytesIO(raw))
    if page_number > len(reader.pages):
      raise ValueError("Page is outside the PDF")
    # Layout mode keeps table columns visible in the text representation.
    text = reader.pages[page_number - 1].extract_text(extraction_mode="layout") or ""
    return dict(result, page_count=len(reader.pages), text=text[:MAX_TEXT],
                truncated=len(text) > MAX_TEXT,
                needs_visual=not text.strip())

  if mode not in ("overview", "detail"):
    raise ValueError("Unknown view mode")
  if pdf:
    with pdfium.PdfDocument(raw) as doc:
      if page_number > len(doc):
        raise ValueError("Page is outside the PDF")
      with closing(doc[page_number - 1]) as page:
        width, height = page.get_size()
        if min(width, height) <= 0 or not math.isfinite(width + height):
          raise ValueError("Invalid PDF page size")
        span = max(width * (x1 - x0), height * (y1 - y0))
        scale = min(4, MAX_EDGE / span)
        margins = (x0 * width, (1 - y1) * height, (1 - x1) * width, y0 * height)
        # PDFium applies crop margins to the rotated view, keeping the overview coordinates valid.
        with closing(page.render(scale=scale, crop=margins)) as bitmap:
          image = bitmap.to_pil().convert("RGB").copy()
        result.update(page_count=len(doc), rotation=page.get_rotation(),
                      source_size_units=[width, height])
  else:
    if page_number != 1:
      raise ValueError("Raster drawings have a single view")
    with warnings.catch_warnings():
      warnings.simplefilter("error", Image.DecompressionBombWarning)
      with Image.open(io.BytesIO(raw)) as opened:
        if opened.format not in ("PNG", "JPEG", "WEBP"):
          raise ValueError("Expected PNG, JPEG or WebP")
        oriented = ImageOps.exif_transpose(opened)
        width, height = oriented.size
        region = oriented.crop((math.floor(x0 * width), math.floor(y0 * height),
                                math.ceil(x1 * width), math.ceil(y1 * height)))
        image = Image.new("RGB", region.size, "white")
        rgba = region.convert("RGBA")
        image.paste(rgba, mask=rgba.getchannel("A"))
    result["source_size_pixels"] = [width, height]
  image.thumbnail((MAX_EDGE, MAX_EDGE), Image.Resampling.LANCZOS)
  out = io.BytesIO()
  image.save(out, "PNG")
  mime_type = "image/png"
  if out.tell() > MAX_VISUAL_BYTES:
    mime_type = "image/jpeg"
    for quality in (85, 72, 60):
      out = io.BytesIO()
      image.save(out, "JPEG", quality=quality, subsampling=0)
      if out.tell() <= MAX_VISUAL_BYTES:
        break
  if mode == "overview" and out.tell() > MAX_VISUAL_BYTES:
    # Keep the whole-sheet coordinates available even for a dense raster.
    for edge in (1024, 768):
      image.thumbnail((edge, edge), Image.Resampling.LANCZOS)
      out = io.BytesIO()
      image.save(out, "JPEG", quality=60, subsampling=2)
      if out.tell() <= MAX_VISUAL_BYTES:
        break
  if out.tell() > MAX_VISUAL_BYTES:
    raise ValueError("This view exceeds 256 KiB. Reread a smaller region.")
  return dict(result, box=crop, coordinates="normalized from the displayed top-left",
              size_pixels=list(image.size), mime_type=mime_type,
              image_b64=base64.b64encode(out.getvalue()).decode())


if __name__ == "__main__":
  # Bound malformed file expansion separately from the container's overall memory budget.
  if sys.platform == "linux":
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (1 << 30, 1 << 30))
  try:
    print(json.dumps(inspect(json.load(sys.stdin))))
  except (ValueError, OSError, RuntimeError, MemoryError,
          Image.DecompressionBombError, Image.DecompressionBombWarning) as exc:
    sys.exit(f"{type(exc).__name__}: {exc}")
