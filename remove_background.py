#!/usr/bin/env python3
"""
Background removal script v2 (Python 3.11+, built on numpy/scipy)

An improved version of v1. It fixes the two quality problems caused by the old
color-threshold approach (--outer-only), which only ever "erased" or "kept" a pixel.

  Problem 1) Jagged edges — alpha was only 0 or 255, so anti-aliasing was lost
  Problem 2) White halo — the background white blended into edge pixels remained

─────────────────────────────────────────────────────────────
 What does this script do? (a guide for first-time users)
─────────────────────────────────────────────────────────────
  It is a program that erases the background from an image file (PNG, JPG, etc.)
  and turns it into a PNG with a transparent background. For example, if you feed
  it an icon drawn on a white background, only the white background disappears and
  a new transparent PNG containing just the icon is created. The original file is
  neither deleted nor modified — it stays exactly as it was.

  ▶ What you need
    1) Python 3.11 or newer (check with `python3 --version` in a terminal.
       If it is not installed, download the latest version from python.org)
    2) An internet connection — on the first run the script automatically installs
       the libraries it needs (numpy, scipy, Pillow, and rembg in some cases).
       Once they are installed you can keep using it without an internet connection.

  ▶ How to run it (same for the macOS Terminal and the Windows Command Prompt)
    1) Open a terminal (or command prompt) and move to the folder containing this script.
         cd path_to_the_folder_where_the_script_is_saved
    2) Run it with the name of the image file whose background you want to remove.
         python3 remove_background.py my_image.png
    3) When it finishes, a new file `my_image_nobg.png` appears in the same folder.
    4) Open the new file in an image viewer to check that the background was removed
       properly. (Transparent areas are usually shown as a gray/white checkerboard)

  ▶ Common problems
    - "python3: command not found" (or "'python3' is not recognized as an internal
      command") → Python is not installed, or it is not registered on your PATH.
      Install it from python.org, then open a new terminal and try again.
    - "This script requires Python 3.11 or newer" → the installed Python version
      is too old. Install the latest version and run it again.
    - It stops with an unfamiliar error message → copy the entire error message and
      search for it, or ask for help and include the message.
    - Part of the background is still left in the result → try whichever of the
      "4 modes" below fits your situation (--soft, --ai, etc.).

  If you just run it without any options, "1) Solid mode" below is applied by default.
  Options are only there for when you are not happy with the result —
  see the "Options" section below for the full list and the "Examples" section
  for sample commands.

─────────────────────────────────────────────────────────────
 The 4 modes (advanced — read this when you want a different result)
─────────────────────────────────────────────────────────────
  1) Solid mode (the default; can also be given explicitly with --solid)  ★ new, recommended for icon packs
     - 2x supersampling by default: upscale (LANCZOS) → process → downscale with
       premultiplied alpha. Edge anti-aliasing comes out noticeably smoother than
       processing at the original size
     - The foreground is decided by a majority vote across 3 rembg silhouettes
       (primary model on the original / primary model on the contrast-boosted input /
       auxiliary model on the original) → even if one model misses a cream or pastel
       badge or wrongly includes a shadow, the others correct it. In areas with only
       one vote, only thick blobs (a missed badge) are accepted and thin ones
       (shadow streaks) are discarded. Colors are taken from the original, so the
       resulting colors do not change
     - The interior of the silhouette is forced fully opaque, and the ±band pixels
       around the edge get uniform anti-aliasing from a blurred mask
     - Color-expansion defringe: the RGB of edge pixels is replaced with the color of
       the nearest interior pixel → the background white component vanishes entirely,
       so there is no fringe even on a dark background
     - This fixes both the semi-transparent blotches rembg leaves inside pastel badges
       and the white blotches the color-threshold approach leaves on faint highlights
       and shadows on the background side

  2) Soft mode (--soft)  ★ new, works without installing rembg
     - Finding the background region with an outer flood fill is the same as before
       (white areas inside the subject are preserved)
     - Pixels in the edge band are given continuous alpha (0-255) based on the color
       distance ratio, which restores the original anti-aliasing, and defringing
       removes the white outline
     - However, images with a wide, faint highlight/shadow gradient on the background
       side can leave blotches → use solid mode in that case

  3) AI mode (--ai)
     - Saves the output of the rembg deep learning model as-is. Good for photos and
       complex backgrounds
     - Semi-transparent blotches can appear inside pastel badges → use solid mode in
       that case

  4) Hard mode (--hard)
     - The same binary processing as the old --outer-only (kept only for comparison
       and debugging)

─────────────────────────────────────────────────────────────
 Options
─────────────────────────────────────────────────────────────
  --solid           Solid mode (the default; running without the flag is identical)
  --soft            Soft mode (color-threshold based, rembg not required)
  --ai              AI (rembg) raw output mode
  --hard            The old binary flood fill mode (for comparison)
  --color R,G,B     Specify the background color directly (default: auto-detected as
                    the median of the 1px border). Used only with --soft/--hard
  --tolerance N     Color tolerance for background detection, L1 distance (default: 15)
                    If the background is not a solid color, try raising it to 20-40.
                    Used only with --soft/--hard
  --band N          Width of the soft edge band (in pixels, default: 2). Used with
                    --solid/--soft
  --min-size N      Isolated foreground fragments smaller than this size (in pixels)
                    are removed as noise (default: 32, 0 disables it).
                    Used with --solid/--soft/--hard
  --model NAME      Primary rembg model (default: isnet-general-use). Used with
                    --solid/--ai. Solid mode automatically uses an auxiliary model
                    (u2net) alongside it
  --supersample N   Processing scale factor (default: 2). Upscale → process → downscale
                    improves edge quality. 1 processes at the original size.
                    Used only with --solid
  --enhance N       Contrast boost factor for silhouette extraction (default: 3.0,
                    1 disables it). Keeps the model from missing faint cream-colored
                    badges. Used only with --solid
  --output PATH     Output file path (default: originalfilename_nobg.png).
                    Only when there is a single input
  --output-dir PATH Output directory — the file name matches the input. For batch
                    processing several inputs
                    (if you pass multiple inputs, the model is loaded only once)

─────────────────────────────────────────────────────────────
 Examples
─────────────────────────────────────────────────────────────
  [Simplest form, run without options] Saved as "filename_nobg.png" in the same folder
  $ python3 remove_background.py my_image.png

  [Solid mode + explicit output path] Icon on a white background — smooth edges,
  no blotches, no white outline
  $ python3 remove_background.py MyIconShop/images/minimal_app_icons/guitar.png \
      --output MyIconShop/etsy_listing/minimal_app_icons/icons/guitar.png

  [Soft mode] Color-based processing without installing rembg
  $ python3 remove_background.py logo.png --soft

  [AI mode] Photos and complex backgrounds
  $ python3 remove_background.py photo.jpg --ai

  [Manual background color + wider tolerance] (soft mode)
  $ python3 remove_background.py banner.png --soft --color "240,240,240" --tolerance 30
"""

import sys
import subprocess
import argparse
from pathlib import Path

if sys.version_info < (3, 11):
    v = sys.version_info
    print(f"[Error] This script requires Python 3.11 or newer (current: {v.major}.{v.minor}).", file=sys.stderr)
    print("Install the latest Python, then check the version with 'python3 --version'.", file=sys.stderr)
    sys.exit(1)

from typing import TypeAlias

RGB: TypeAlias = tuple[int, int, int]


def ensure_packages(packages: list[str]) -> None:
    for pkg in packages:
        mod = {"Pillow": "PIL"}.get(pkg, pkg.replace("-", "_"))
        try:
            __import__(mod)
        except ImportError:
            print(f"[Installing] {pkg}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg, "-q"])


def _detect_bg_color(rgb, np) -> "tuple":
    """Detect the background color from the median of the 1px border pixels (more robust to noise than averaging the 4 corners)."""
    border = np.concatenate([
        rgb[0, :], rgb[-1, :], rgb[1:-1, 0], rgb[1:-1, -1]
    ])
    color = np.median(border, axis=0)
    print(f"  Background color auto-detected: RGB({int(color[0])}, {int(color[1])}, {int(color[2])})")
    return color


def remove_bg_soft(
    input_path: Path,
    output_path: Path,
    bg_color: RGB | None,
    tolerance: int,
    band: int,
    min_size: int = 32,
    hard: bool = False,
) -> None:
    """Outer flood fill + continuous edge alpha + defringe. With hard=True, the old binary approach."""
    ensure_packages(["numpy", "scipy", "Pillow"])
    import numpy as np
    from PIL import Image
    from scipy import ndimage

    label = "Hard (binary)" if hard else "Soft"
    print(f"[{label} mode] Removing background: {input_path.name}")

    img = Image.open(input_path).convert("RGBA")
    arr = np.asarray(img, dtype=np.float32)
    rgb, orig_alpha = arr[..., :3], arr[..., 3]

    bg = (np.array(bg_color, dtype=np.float32) if bg_color is not None
          else _detect_bg_color(rgb, np))

    # L1 color distance from the background color
    dist = np.abs(rgb - bg).sum(axis=2)

    # 1) Among the background candidates (color distance <= tolerance), only regions
    #    connected to the image border are confirmed as background
    #    → white areas inside the icon are not connected to the border, so they are preserved
    core = dist <= tolerance
    labels, _ = ndimage.label(core)
    edge_labels = np.unique(np.concatenate([
        labels[0, :], labels[-1, :], labels[:, 0], labels[:, -1]
    ]))
    edge_labels = edge_labels[edge_labels != 0]
    bg_mask = np.isin(labels, edge_labels)

    # 1-2) Remove tiny specks: among the foreground fragments left after background
    #      detection, isolated fragments smaller than min_size are treated as noise
    #      (faint specks in the original) and made transparent as well
    if min_size > 0:
        fg_labels, n_fg = ndimage.label(~bg_mask)
        if n_fg > 0:
            sizes = np.bincount(fg_labels.ravel())
            tiny_ids = np.where(sizes < min_size)[0]
            tiny_ids = tiny_ids[tiny_ids != 0]  # label 0 is the background, so exclude it
            tiny = np.isin(fg_labels, tiny_ids)
            n_specks = int(tiny.sum())
            if n_specks:
                print(f"  Tiny specks removed: {n_specks:,} pixels")
            bg_mask |= tiny

    if hard:
        alpha = np.where(bg_mask, 0.0, 1.0)
    else:
        # 2) Edge band: the foreground-side pixels within band pixels of the background.
        #    These pixels are anti-aliased pixels in the original where the background
        #    and foreground colors are blended, so we recover the "blend ratio" as alpha.
        dilated = ndimage.binary_dilation(bg_mask, iterations=band)
        band_mask = dilated & ~bg_mask

        # Per-pixel foreground reference color distance (ref): take the color distance of
        # definite foreground outside the band from the surrounding area.
        # If the badge is cream-colored (similar to the background) ref becomes small, and
        # if it is a strong color ref becomes large, so either way the ratio
        # alpha = dist/ref comes out close to the actual blend ratio.
        conf_dist = np.where(dilated, 0.0, dist)
        ref = ndimage.maximum_filter(conf_dist, size=2 * band + 3)
        ref = np.maximum(ref, 2.0 * tolerance)  # lower bound for when there is no definite foreground nearby

        t0 = 0.25 * tolerance  # distances at or below this are treated as pure background
        grad = np.clip((dist - t0) / np.maximum(ref - t0, 1e-6), 0.0, 1.0)

        alpha = np.where(bg_mask, 0.0, np.where(band_mask, grad, 1.0))

        # 3) Defringe: for a semi-transparent pixel C = a*F + (1-a)*B, solve back for the
        #    foreground color F to remove the background white component (if left in, it
        #    shows up as a white outline on a dark background)
        semi = band_mask & (alpha > 0.01) & (alpha < 1.0)
        a3 = np.maximum(alpha[..., None], 0.05)
        fg_est = np.clip(bg + (rgb - bg) / a3, 0.0, 255.0)
        rgb = np.where(semi[..., None], fg_est, rgb)

    out = np.dstack([rgb, np.minimum(orig_alpha, alpha * 255.0)])
    Image.fromarray(out.round().astype(np.uint8), "RGBA").save(output_path)

    n_bg = int(bg_mask.sum())
    n_semi = int(((alpha > 0.0) & (alpha < 1.0)).sum())
    print(f"  Pixels made transparent: {n_bg:,} / Semi-transparent edge pixels: {n_semi:,}")
    print(f"[Done] Saved: {output_path}")


_sessions: dict = {}


def _get_session(model: str):
    """rembg model session cache — loads the model only once when batch processing several files."""
    from rembg import new_session

    if model not in _sessions:
        _sessions[model] = new_session(model)
    return _sessions[model]


def remove_bg_ai(input_path: Path, output_path: Path, model: str) -> None:
    """Remove the background with the rembg AI model (good for photos and complex backgrounds)."""
    ensure_packages(["rembg", "Pillow"])
    from rembg import remove

    print(f"[AI mode] Removing background: {input_path.name} (model: {model})")
    result = remove(input_path.read_bytes(), session=_get_session(model))
    output_path.write_bytes(result)
    print(f"[Done] Saved: {output_path}")


def remove_bg_solid(
    input_path: Path,
    output_path: Path,
    model: str,
    band: int,
    min_size: int,
    supersample: int = 2,
    enhance: float = 3.0,
) -> None:
    """Hybrid: decide the foreground by majority vote across 3 rembg silhouettes, and force the interior fully opaque.

    - rembg is generally accurate at deciding background/foreground 'regions', but
      depending on the model and the input it misses cream/pastel badges that are
      almost the same color as the background, either entirely or partially.
      (u2net sometimes catches images that isnet misses, and vice versa.
       A contrast-boosted input sometimes catches them and sometimes makes them
       get missed instead.)
    - So three silhouettes are extracted — (1) model on the original input,
      (2) model on the contrast-boosted input, (3) auxiliary model on the original
      input — and the majority vote (2 or more votes) is accepted by default, while
      areas with only 1 vote are additionally accepted only if they are a
      "thick blob" (a missed badge fragment).
      Thin 1-vote areas (shadow streaks, edge jitter) are discarded.
    - The silhouettes are extracted at the original resolution (with an upscaled input,
      faint edges get blurred and misjudgments increase). Only the pixel processing is
      done at the supersample resolution.
    - Forcing the interior opaque + a blurred-mask alpha over the band pixels at the
      edge + color-expansion defringing solve the semi-transparent blotch and white
      outline problems.
    - If supersample > 1, processing happens at the upscaled resolution and the result is
      then downscaled back to the original size with premultiplied alpha → the edge
      anti-aliasing comes out smoother.
    """
    ensure_packages(["rembg", "numpy", "scipy", "Pillow"])
    import numpy as np
    from PIL import Image
    from io import BytesIO
    from rembg import remove
    from scipy import ndimage

    aux_model = "u2net" if model != "u2net" else "isnet-general-use"
    print(f"[Solid mode] Removing background: {input_path.name} "
          f"(models: {model}+{aux_model}, supersampling: x{supersample}, contrast boost: x{enhance})")

    orig = Image.open(input_path).convert("RGBA")
    w, h = orig.size

    # 0) Supersampling: processing at an upscaled resolution gives finer gradation in the
    #    edge alpha, and the final downscale averages it out, making outlines much smoother
    work = orig
    if supersample > 1:
        work = orig.resize((w * supersample, h * supersample), Image.LANCZOS)
        band *= supersample
        min_size *= supersample * supersample

    arr = np.asarray(work, dtype=np.float32)
    rgb, orig_alpha = arr[..., :3], arr[..., 3]

    def _clean(mask):
        """Fill interior holes + remove isolated fragments smaller than min_size"""
        mask = ndimage.binary_fill_holes(mask)
        if min_size > 0:
            labels, n = ndimage.label(mask)
            if n > 1:
                sizes = np.bincount(labels.ravel())
                tiny = np.where(sizes < min_size)[0]
                tiny = tiny[tiny != 0]
                mask &= ~np.isin(labels, tiny)
        return mask

    def _silhouette(img_rgb, model_name):
        """Extract the silhouette at the original resolution → upscale to a working-resolution mask"""
        buf = BytesIO()
        img_rgb.save(buf, "PNG")
        result = remove(buf.getvalue(), session=_get_session(model_name))
        a = np.asarray(Image.open(BytesIO(result)).convert("RGBA"), dtype=np.float32)[..., 3]
        if supersample > 1:
            a = np.asarray(Image.fromarray(a).resize(
                (w * supersample, h * supersample), Image.BILINEAR), dtype=np.float32)
        return _clean(a > 127.0)

    # 1) Three silhouettes: model on the original / model on contrast-boosted / auxiliary model on the original
    orig_rgb = orig.convert("RGB")
    src = np.asarray(orig_rgb, dtype=np.float32)
    enhanced = np.clip(255.0 - enhance * (255.0 - src), 0.0, 255.0).astype(np.uint8)
    masks = [
        _silhouette(orig_rgb, model),
        _silhouette(Image.fromarray(enhanced), model),
        _silhouette(orig_rgb, aux_model),
    ]

    # 2) Majority consensus: 2 or more votes are accepted outright. Among the 1-vote areas,
    #    only "thick blobs" away from the confirmed region (a faint badge fragment that only
    #    one model caught) are added, and thin ones (shadow streaks, edge jitter) are discarded
    votes = np.zeros(masks[0].shape, dtype=np.uint8)
    for m in masks:
        votes += m
    agree = votes >= 2
    union = votes >= 1
    fg = union.copy()
    cand = union & ~ndimage.binary_dilation(agree, iterations=4 * max(supersample, 1))
    cand_labels, n_cand = ndimage.label(cand)
    if n_cand:
        thick_core = ndimage.distance_transform_edt(cand) > 12 * max(supersample, 1)
        keep_ids = np.unique(cand_labels[thick_core])
        keep_ids = keep_ids[keep_ids != 0]
        thin = cand & ~np.isin(cand_labels, keep_ids)
        fg &= ~thin
    fg = _clean(fg)

    # 3) The interior is fully opaque (255), and the ±band pixels around the silhouette edge
    #    get uniform anti-aliasing from a Gaussian blur of the mask
    inner = ndimage.binary_erosion(fg, iterations=band)
    edge_zone = ndimage.binary_dilation(fg, iterations=band) & ~inner
    blur = ndimage.gaussian_filter(fg.astype(np.float32), sigma=1.0 * max(supersample, 1))
    alpha = np.where(inner, 1.0, np.where(edge_zone, blur, 0.0))

    # 4) Color-expansion defringe: replace the RGB of edge-band pixels with the color of the
    #    nearest interior (definite foreground) pixel. The background white blended into the
    #    edge pixels disappears entirely, so no bright fringe appears even when composited
    #    onto a dark background.
    _, (iy, ix) = ndimage.distance_transform_edt(~inner, return_indices=True)
    rgb = np.where(edge_zone[..., None], rgb[iy, ix], rgb)

    out = np.dstack([rgb, np.minimum(orig_alpha, alpha * 255.0)])
    result_img = Image.fromarray(out.round().astype(np.uint8), "RGBA")

    # 5) Downscale back to the original size (premultiplied alpha — a plain RGBA downscale
    #    bleeds the color of transparent pixels into the edge and creates a halo, so we
    #    downscale with alpha multiplied in and then undo it)
    if supersample > 1:
        result_img = _downscale_premultiplied(result_img, (w, h), np)

    result_img.save(output_path)

    a_final = np.asarray(result_img, dtype=np.float32)[..., 3]
    n_semi = int(((a_final > 0.0) & (a_final < 255.0)).sum())
    print(f"  Foreground pixels: {int((a_final > 0).sum()):,} / Semi-transparent edge pixels: {n_semi:,}")
    print(f"[Done] Saved: {output_path}")


def _downscale_premultiplied(img, size: tuple[int, int], np):
    """Downscale an RGBA image using premultiplied alpha to prevent edge halos."""
    from PIL import Image

    arr = np.asarray(img, dtype=np.float32)
    a = arr[..., 3:] / 255.0
    premultiplied = arr[..., :3] * a
    channels = [
        np.asarray(Image.fromarray(premultiplied[..., i]).resize(size, Image.LANCZOS))
        for i in range(3)
    ]
    alpha = np.clip(np.asarray(Image.fromarray(a[..., 0] * 255.0).resize(size, Image.LANCZOS)), 0.0, 255.0)
    safe = np.maximum(alpha / 255.0, 1e-4)[..., None]
    rgb = np.clip(np.stack(channels, axis=-1) / safe, 0.0, 255.0)
    out = np.dstack([rgb, alpha])
    return Image.fromarray(out.round().astype(np.uint8), "RGBA")


def parse_color(value: str) -> RGB:
    parts = [int(v.strip()) for v in value.split(",")]
    if len(parts) < 3:  # noqa: PLR2004
        raise argparse.ArgumentTypeError("Enter the color in 'R,G,B' format (e.g. 255,255,255)")
    return (parts[0], parts[1], parts[2])


def main() -> None:
    parser = argparse.ArgumentParser(description="Image background removal v2 (solid/soft edges + defringe)")
    parser.add_argument("input", nargs="+",
                        help="Input image file path (several can be given — the model is loaded only once)")
    parser.add_argument("--solid", action="store_true",
                        help="Solid mode: AI silhouette + forced opaque interior + edge defringe (default)")
    parser.add_argument("--soft", action="store_true",
                        help="Soft mode: flood fill + continuous edge alpha + defringe (rembg not required)")
    parser.add_argument("--ai", action="store_true",
                        help="AI (rembg) raw output mode")
    parser.add_argument("--hard", action="store_true",
                        help="The old binary flood fill mode (for comparison and debugging)")
    parser.add_argument("--color", type=parse_color, default=None,
                        help="Specify the background color (e.g. '255,255,255'). Auto-detected if omitted. Ignored with --ai")
    parser.add_argument("--tolerance", type=int, default=15,
                        help="L1 color tolerance for background detection (default: 15). Ignored with --ai")
    parser.add_argument("--band", type=int, default=2,
                        help="Width of the soft edge band (in pixels, default: 2). Used only with --soft")
    parser.add_argument("--min-size", type=int, default=32,
                        help="Isolated foreground fragments smaller than this size (in pixels) are removed as noise (default: 32, 0 disables it)")
    parser.add_argument("--model", default="isnet-general-use",
                        help="rembg model name (default: isnet-general-use). Used with --solid/--ai")
    parser.add_argument("--supersample", type=int, default=2,
                        help="Processing scale factor (default: 2). Upscale → process → downscale makes edges smoother. "
                             "1 processes at the original size. Used only with --solid")
    parser.add_argument("--enhance", type=float, default=3.0,
                        help="Contrast boost factor for silhouette extraction (default: 3.0). Prevents faint badges "
                             "whose color is similar to the background from being missed. 1 means no boost. Used only with --solid")
    parser.add_argument("--output", default=None,
                        help="Output file path (default: originalfilename_nobg.png). Only usable with a single input")
    parser.add_argument("--output-dir", default=None,
                        help="Output directory (the file is saved with the same name as the input). Use when processing several inputs")
    args = parser.parse_args()

    if sum([args.solid, args.soft, args.ai, args.hard]) > 1:
        print("[Error] Choose only one of --solid / --soft / --ai / --hard.", file=sys.stderr)
        sys.exit(1)
    if args.output and len(args.input) > 1:
        print("[Error] With multiple inputs, use --output-dir instead of --output.", file=sys.stderr)
        sys.exit(1)

    for raw in args.input:
        input_path = Path(raw)
        if not input_path.exists():
            print(f"[Error] File not found: {input_path}", file=sys.stderr)
            sys.exit(1)

        if args.output:
            output_path = Path(args.output)
        elif args.output_dir:
            out_dir = Path(args.output_dir)
            out_dir.mkdir(parents=True, exist_ok=True)
            output_path = out_dir / input_path.name
        else:
            output_path = input_path.with_name(input_path.stem + "_nobg.png")

        if args.ai:
            remove_bg_ai(input_path, output_path, args.model)
        elif args.soft or args.hard:
            remove_bg_soft(input_path, output_path, args.color,
                           args.tolerance, args.band, args.min_size, hard=args.hard)
        else:
            remove_bg_solid(input_path, output_path, args.model, args.band,
                            args.min_size, args.supersample, args.enhance)


if __name__ == "__main__":
    main()
