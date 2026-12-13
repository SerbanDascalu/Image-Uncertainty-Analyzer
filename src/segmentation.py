"""Image loading, validation, and simple multi-class segmentation."""

from pathlib import Path
from typing import Tuple

import numpy as np
from PIL import Image, UnidentifiedImageError


VALID_EXTENSIONS = (".png", ".jpg", ".jpeg")


def load_image_rgb(
    file_path: str | Path,
    min_dims: Tuple[int, int] = (16, 16),
    max_dims: Tuple[int, int] = (4096, 4096),
) -> np.ndarray:
    """Load an image file, check validity and size, and return an RGB array.

    Args:
        file_path: Path to the image file on disk.
        min_dims: Minimum allowed width and height as a tuple.
        max_dims: Maximum allowed width and height as a tuple.

    Returns:
        NumPy array of shape (H, W, 3) with dtype uint8.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the format, size, or image data is invalid.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Nu am gasit fisierul: {path}")
    if not path.is_file():
        raise ValueError(f"Calea nu indica un fisier: {path}")

    ext = path.suffix.lower()
    if ext not in VALID_EXTENSIONS:
        raise ValueError(f"Format neacceptat ({ext}). Foloseste PNG sau JPG.")

    try:
        with Image.open(path) as img:
            img.verify()
        with Image.open(path) as img:
            w, h = img.size
            min_w, min_h = min_dims
            max_w, max_h = max_dims
            if w < min_w or w > max_w or h < min_h or h > max_h:
                raise ValueError(
                    f"Dimensiuni invalide ({w}x{h}). Interval acceptat: "
                    f"{min_w}x{min_h} .. {max_w}x{max_h}."
                )
            rgb = img.convert("RGB")
            arr = np.asarray(rgb, dtype=np.uint8)
    except (UnidentifiedImageError, OSError) as err:
        raise ValueError(f"Fisierul imagine pare corupt ({path}): {err}") from err

    if arr.size == 0 or arr.ndim != 3 or arr.shape[2] != 3:
        raise ValueError("Imaginea incarcata nu are formatul RGB asteptat.")

    return arr


def build_intensity_mask(image_rgb: np.ndarray, num_classes: int = 3) -> np.ndarray:
    """Create a 2D class mask by splitting brightness percentiles.

    Args:
        image_rgb: Input RGB array of shape (H, W, 3).
        num_classes: Number of target classes (at least 2).

    Returns:
        2D integer mask of shape (H, W) with values from 0 to num_classes - 1.

    Raises:
        ValueError: If the input array or class count is invalid.
    """
    if not isinstance(image_rgb, np.ndarray) or image_rgb.ndim != 3 or image_rgb.shape[2] != 3:
        raise ValueError("image_rgb trebuie sa fie un array 3D de forma (H, W, 3).")
    if num_classes < 2:
        raise ValueError("num_classes trebuie sa fie cel putin 2.")

    r = image_rgb[:, :, 0].astype(np.float32)
    g = image_rgb[:, :, 1].astype(np.float32)
    b = image_rgb[:, :, 2].astype(np.float32)
    luminance = 0.299 * r + 0.587 * g + 0.114 * b

    percent_points = np.linspace(0.0, 100.0, num_classes + 1)[1:-1]
    cuts = np.percentile(luminance, percent_points)

    mask = np.zeros(luminance.shape, dtype=np.int32)
    for class_id, cut in enumerate(cuts, start=1):
        mask[luminance >= cut] = class_id

    return mask