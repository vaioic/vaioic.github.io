import argparse
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps, ImageSequence

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".tif", ".tiff"}


def is_animated_image(img: Image.Image) -> bool:
    """Check whether a Pillow image contains multiple frames.

    Parameters
    ----------
    img : Image.Image
        Opened Pillow image instance.

    Returns
    -------
    bool
        True if the image has more than one frame, False otherwise.
    """
    return bool(getattr(img, "is_animated", False) and getattr(img, "n_frames", 1) > 1)


def is_already_web_ready(
    image_path: Path,
    img: Image.Image,
    max_width: int,
    max_height: int,
    max_bytes: int,
) -> bool:
    """Determine whether an image already meets web size and dimension targets.

    Parameters
    ----------
    image_path : Path
        Path to the source image file.
    img : Image.Image
        Opened Pillow image instance.
    max_width : int
        Maximum allowed width in pixels.
    max_height : int
        Maximum allowed height in pixels.
    max_bytes : int
        Maximum target file size in bytes.

    Returns
    -------
    bool
        True if the image is already within dimension and file size limits,
        False otherwise.
    """
    width, height = img.size
    file_size = image_path.stat().st_size
    return width <= max_width and height <= max_height and file_size <= max_bytes


def resize_frame_if_needed(
    frame: Image.Image, max_width: int, max_height: int
) -> Image.Image:
    """Resize a single image frame proportionally if it exceeds bounds.

    Parameters
    ----------
    frame : Image.Image
        Single image frame to inspect and optionally resize.
    max_width : int
        Maximum allowed width in pixels.
    max_height : int
        Maximum allowed height in pixels.

    Returns
    -------
    Image.Image
        Resized frame if larger than bounds, otherwise a copy of the frame.
    """
    width, height = frame.size
    frame_copy = frame.copy()
    if width <= max_width and height <= max_height:
        return frame_copy

    frame_copy.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
    return frame_copy


def _target_suffix_and_format(suffix: str) -> tuple[str, str]:
    """Determine the output extension and Pillow format for a source suffix.

    Parameters
    ----------
    suffix : str
        Lowercase source file extension including the leading dot.

    Returns
    -------
    tuple[str, str]
        Output file extension and Pillow format name.
    """
    if suffix == ".png":
        return ".jpg", "JPEG"

    mapping = {
        ".jpg": (".jpg", "JPEG"),
        ".jpeg": (".jpeg", "JPEG"),
        ".webp": (".webp", "WEBP"),
        ".gif": (".gif", "GIF"),
        ".tif": (".tif", "TIFF"),
        ".tiff": (".tiff", "TIFF"),
    }
    return mapping[suffix]


def _normalize_frame_mode(frame: Image.Image, fmt: str) -> Image.Image:
    """Convert a frame's color mode to suit the target Pillow format.

    Parameters
    ----------
    frame : Image.Image
        Frame to normalize.
    fmt : str
        Target Pillow format name (e.g., ``"JPEG"``, ``"WEBP"``, ``"GIF"``).

    Returns
    -------
    Image.Image
        Frame with a compatible color mode.
    """
    if fmt == "JPEG":
        if frame.mode in {"RGBA", "LA"} or (
            frame.mode == "P" and "transparency" in frame.info
        ):
            rgba = frame.convert("RGBA")
            background = Image.new("RGB", rgba.size, (255, 255, 255))
            background.paste(rgba, mask=rgba.split()[-1])
            return background
        if frame.mode != "RGB":
            return frame.convert("RGB")
        return frame

    if fmt == "WEBP":
        has_alpha = "A" in frame.getbands() or (
            frame.mode == "P" and "transparency" in frame.info
        )
        target_mode = "RGBA" if has_alpha else "RGB"
        return frame.convert(target_mode) if frame.mode != target_mode else frame

    return frame


def prepare_frames(
    img: Image.Image,
    fmt: str,
    max_width: int,
    max_height: int,
) -> list[Image.Image]:
    """Extract, normalize orientation, resize, and convert frames for output.

    Parameters
    ----------
    img : Image.Image
        Opened Pillow image instance (static or animated).
    fmt : str
        Target Pillow format name.
    max_width : int
        Maximum allowed width in pixels.
    max_height : int
        Maximum allowed height in pixels.

    Returns
    -------
    list[Image.Image]
        List of processed frames ready for encoding.
    """
    animated = is_animated_image(img)
    raw_frames = (
        [frame.copy() for frame in ImageSequence.Iterator(img)]
        if animated
        else [ImageOps.exif_transpose(img)]
    )

    processed_frames: list[Image.Image] = []
    for frame in raw_frames:
        resized = resize_frame_if_needed(frame, max_width, max_height)
        normalized = _normalize_frame_mode(resized, fmt)
        processed_frames.append(normalized)

    return processed_frames


def encode_image_with_format(
    frames: list[Image.Image],
    fmt: str,
    quality: int,
    duration: int | list[int] = 100,
    loop: int = 0,
) -> bytes:
    """Encode static or animated frames in the specified format.

    Parameters
    ----------
    frames : list[Image.Image]
        Sequence of processed frames.
    fmt : str
        Target Pillow format name.
    quality : int
        Quality setting from 1 to 100.
    duration : int or list[int], optional
        Frame duration in milliseconds for animated images. Default is 100.
    loop : int, optional
        Number of animation loops (0 for infinite). Default is 0.

    Returns
    -------
    bytes
        Encoded image data.
    """
    buffer = BytesIO()
    save_kwargs: dict = {"format": fmt}

    if fmt == "JPEG":
        save_kwargs.update({"quality": quality, "optimize": True, "progressive": True})
    elif fmt == "WEBP":
        save_kwargs.update({"quality": quality, "method": 6})
    elif fmt == "GIF":
        save_kwargs.update({"optimize": True})

    if len(frames) > 1:
        save_kwargs.update(
            {
                "save_all": True,
                "append_images": frames[1:],
                "duration": duration,
                "loop": loop,
            }
        )
        if fmt == "WEBP":
            save_kwargs["minimize_size"] = True

    frames[0].save(buffer, **save_kwargs)
    return buffer.getvalue()


def compress_image_to_target(
    frames: list[Image.Image],
    fmt: str,
    quality: int,
    max_bytes: int,
    duration: int | list[int] = 100,
    loop: int = 0,
    min_quality: int = 65,
) -> tuple[bytes, int]:
    """Compress frames in the target format, stepping down quality if over max_bytes.

    Parameters
    ----------
    frames : list[Image.Image]
        Sequence of processed frames.
    fmt : str
        Target Pillow format name.
    quality : int
        Starting quality value (1 to 100).
    max_bytes : int
        Target maximum size in bytes.
    duration : int or list[int], optional
        Frame duration in milliseconds for animated images. Default is 100.
    loop : int, optional
        Number of animation loops (0 for infinite). Default is 0.
    min_quality : int, optional
        Lowest quality floor allowed when trying to fit within max_bytes.
        Default is 65.

    Returns
    -------
    tuple[bytes, int]
        Tuple of encoded image bytes and the quality level used.
    """
    current_quality = quality
    data = encode_image_with_format(
        frames, fmt=fmt, quality=current_quality, duration=duration, loop=loop
    )

    if fmt in {"JPEG", "WEBP"}:
        while len(data) > max_bytes and current_quality > min_quality:
            current_quality = max(min_quality, current_quality - 5)
            data = encode_image_with_format(
                frames,
                fmt=fmt,
                quality=current_quality,
                duration=duration,
                loop=loop,
            )
            if current_quality == min_quality:
                break

    return data, current_quality


def process_directory(
    input_dir: Path,
    output_dir: Path,
    quality: int = 85,
    max_width: int = 1920,
    max_height: int = 1080,
    max_kb: int = 500,
) -> None:
    """Find images in input_dir, convert PNGs to JPG, leave GIFs alone, and save output.

    Parameters
    ----------
    input_dir : Path
        Directory containing source images.
    output_dir : Path
        Directory where compressed images will be written.
    quality : int, optional
        Target image quality (1 to 100). Default is 85.
    max_width : int, optional
        Maximum image width in pixels. Default is 1920.
    max_height : int, optional
        Maximum image height in pixels. Default is 1080.
    max_kb : int, optional
        Target maximum file size in kilobytes before stepping down quality.
        Default is 500.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    max_bytes = max_kb * 1024

    files = [
        p
        for p in input_dir.rglob("*")
        if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS
    ]

    for src_path in files:
        suffix = src_path.suffix.lower()
        if suffix == ".gif":
            print(f"Skipping GIF (left untouched): {src_path}")
            continue

        out_suffix, fmt = _target_suffix_and_format(suffix)
        rel_path = src_path.relative_to(input_dir).with_suffix(out_suffix)
        dst_path = output_dir / rel_path
        dst_path.parent.mkdir(parents=True, exist_ok=True)

        with Image.open(src_path) as img:
            # Always convert PNGs to JPG even if already within size/dimension limits
            if suffix != ".png" and is_already_web_ready(
                src_path, img, max_width, max_height, max_bytes
            ):
                print(f"Skipping (already web-ready): {src_path}")
                continue

            duration = img.info.get("duration", 100)
            loop = img.info.get("loop", 0)
            frames = prepare_frames(
                img, fmt=fmt, max_width=max_width, max_height=max_height
            )

            encoded_bytes, used_quality = compress_image_to_target(
                frames,
                fmt=fmt,
                quality=quality,
                max_bytes=max_bytes,
                duration=duration,
                loop=loop,
            )

            original_size = src_path.stat().st_size
            if suffix != ".png" and len(encoded_bytes) >= original_size:
                print(f"Skipping (no size savings): {src_path}")
                continue

            dst_path.write_bytes(encoded_bytes)
            print(
                f"Saved: {src_path} -> {dst_path} "
                f"({original_size // 1024} KB -> {len(encoded_bytes) // 1024} KB, q={used_quality})"
            )


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the image compression script.

    Returns
    -------
    argparse.Namespace
        Parsed CLI arguments.
    """
    parser = argparse.ArgumentParser(
        description="Convert PNGs to JPGs, leave GIFs untouched, and compress images for the web."
    )
    parser.add_argument(
        "input_dir",
        type=Path,
        help="Path to the input directory containing images.",
    )
    parser.add_argument(
        "output_dir",
        type=Path,
        help="Path to the output directory for processed images.",
    )
    parser.add_argument(
        "-q",
        "--quality",
        type=int,
        default=85,
        choices=range(1, 101),
        metavar="[1-100]",
        help="Target image quality (1-100, default: 85).",
    )
    parser.add_argument(
        "--max-width",
        type=int,
        default=1920,
        help="Maximum width in pixels (default: 1920).",
    )
    parser.add_argument(
        "--max-height",
        type=int,
        default=1080,
        help="Maximum height in pixels (default: 1080).",
    )
    parser.add_argument(
        "--max-kb",
        type=int,
        default=500,
        help="Target max size in KB before gently lowering quality (default: 500).",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    process_directory(
        input_dir=args.input_dir,
        output_dir=args.output_dir,
        quality=args.quality,
        max_width=args.max_width,
        max_height=args.max_height,
        max_kb=args.max_kb,
    )
