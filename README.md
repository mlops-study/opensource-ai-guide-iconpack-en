# Open-Source AI Practical Guide: Icon Pack Edition

<img src="images/book_cover.png" width="800"/>

This repository provides the practice files and supplementary materials for the book **"Open-Source AI Practical Guide: Icon Pack Edition."**

It is organized so that you can copy and run the commands from each chapter directly as you read the book.

---

## Repository Structure

```
.
├── practice-files/          # Practice files for each chapter
│   ├── Chapter_01/          # Setting Up Ollama and Generating Your First Image
│   ├── Chapter_02/          # Mastering Image Parameters — Size, Quality, Reproducibility, and Removal
│   ├── Chapter_03/          # Writing Prompts and the Korean-to-Image Pipeline
│   ├── Chapter_04/          # Creating Prompts with Claude Chat
│   ├── Chapter_05/          # Automating Image Generation with Claude Code
│   ├── Chapter_06/          # Making Images That Sell — Commercial Quality Standards
│   └── Chapter_07/          # Turning AI Images into Income — A Complete Guide to Selling Platforms
├── appendix/                # Appendix PDFs (environment setup guides)
│   ├── Appendix A. Getting Started with the Terminal.pdf
│   ├── Appendix B. Creating Files with a Text Editor.pdf
│   ├── Appendix C. Using Claude.ai Chat.pdf
│   ├── Appendix D. Installing Claude Code.pdf
│   ├── Appendix E. Basic Usage of Claude Code.pdf
│   ├── Appendix F. Installing Python (pyenv).pdf
│   └── Appendix G. Fixing Ollama Image Generation Errors.pdf
├── MyIconShop/               # Real-world icon pack samples (2 sets: minimal / pink 3d)
│   ├── prompts/              # The prompts used to generate the images in images/
│   ├── images/                # Images generated with flux2-klein from those prompts
│   └── etsy_listing/          # Folder of images and copy prepared for selling on Etsy
└── remove_background.py     # Background removal (transparency) script
```

---

## Chapter Overview

| Chapter | Title | Key Topics |
|------|------|-----------|
| Chapter 1 | Setting Up Ollama and Generating Your First Image | Installing Ollama, downloading the flux2-klein and qwen3.5 models, generating your first image |
| Chapter 2 | Mastering Image Parameters | How to use the `--width`, `--height`, `--steps`, `--seed`, and `--negative` flags |
| Chapter 3 | Writing Prompts and the Korean-to-Image Pipeline | Automating Korean translation, building a prompt library, batch generation scripts |
| Chapter 4 | Creating Prompts with Claude Chat | Generating and refining prompts with Claude.ai, planning a style series |
| Chapter 5 | Automating Image Generation with Claude Code | MCP configuration, building a `/generate-image` skill, bulk automated generation |
| Chapter 6 | Making Images That Sell | Checking commercial licenses, what each FLUX version permits |
| Chapter 7 | Turning AI Images into Income | Listing an icon pack on Etsy, ZIP packaging, automating a monthly production routine |

---

## How to Use the Practice Files

Open the `practice.md` file in each chapter folder, find the matching section number from the book, then copy the commands and paste them into your terminal.

```bash
# Create the practice folders (one time only)
mkdir -p ~/book-practice/Chapter0{1,2,3,4,5,6,7}
```

---

## Icon Pack Samples (`MyIconShop/`)

These samples reveal the full process behind the two icon pack sets that were actually created for sale in Chapter 7 (Listing an Icon Pack on Etsy) — **Minimal App Icons** and
**Pink 3D App Icons**.

```
MyIconShop/
├── prompts/                 # The prompts used to generate the images in images/
│   ├── minimal_app_icons/
│   └── pink_3d_app_icons/
├── images/                  # Images generated with flux2-klein from those prompts
│   ├── minimal_app_icons/
│   └── pink_3d_app_icons/
└── etsy_listing/            # Folder with the images and copy needed to sell on Etsy
    ├── minimal_app_icons/
    └── pink_3d_app_icons/
```

| Folder | Contents |
|------|------|
| `prompts/` | The original prompt for each icon (`.md`) plus a work log (`PROGRESS.md`) |
| `images/` | The original icon images generated from the prompts (15 per set) |
| `etsy_listing/` | Background-removed icons ready for sale (`icons/`), the listing thumbnail (`thumbnail/`), the product description (`README.txt`), and the listing details (`LISTING.md`) |

The `prompts/` folder for each set lets you match prompts to the resulting images one-to-one, and the
`etsy_listing/` folder shows exactly how the files were organized when the products were listed on Etsy.

---

## Background Removal Script (`remove_background.py`)

This script removes the background from a generated image and converts it to a transparent PNG. It is a v2 script that pays close attention to edge anti-aliasing and eliminating the white halo, and it supports four methods.

| Method | Command option | Best for |
|------|------------|------------|
| Solid (default) | _(no option)_ / `--solid` | Icon packs and similar work — smooth edges with no speckling or white halo (rembg majority-vote consensus + supersampling) |
| Soft | `--soft` | Color-based anti-aliased edges without installing rembg |
| AI (rembg) | `--ai` | Complex backgrounds, photos, people, and animals |
| Hard | `--hard` | The original binary flood-fill method (for comparison and debugging) |

**Main Options**

| Option | Description |
|------|------|
| `--color R,G,B` | Specify the background color directly (default: auto-detected from the median of the edge border). Only used with `--soft`/`--hard` |
| `--tolerance N` | Color tolerance for deciding what counts as background (default: 15). Only used with `--soft`/`--hard` |
| `--band N` | Width of the soft edge band in pixels (default: 2). Used with `--solid`/`--soft` |
| `--min-size N` | Isolated fragments smaller than this are removed as noise (default: 32; 0 disables it) |
| `--model NAME` | Primary rembg model (default: `isnet-general-use`). Used with `--solid`/`--ai` |
| `--supersample N` | Processing scale factor (default: 2). Upscale → process → downscale to improve edge quality. Only used with `--solid` |
| `--enhance N` | Contrast amplification factor for silhouette extraction (default: 3.0). Only used with `--solid` |
| `--output PATH` | Output file path (only when there is a single input) |
| `--output-dir PATH` | Output directory — use it to batch-process multiple inputs (the model is loaded only once) |

**Usage Examples**

```bash
# Default (solid method) — smooth edges with no speckling or white halo
python remove_background.py icon.png --output icon_nobg.png

# Soft method — color-based processing without installing rembg
python remove_background.py logo.png --soft

# AI method (complex backgrounds and photos)
python remove_background.py photo.jpg --ai

# Specify the background color and tolerance directly (soft method)
python remove_background.py banner.png --soft --color "240,240,240" --tolerance 30

# Batch-process multiple files (the model is loaded only once)
python remove_background.py images/*.png --output-dir ./output
```

> Requires Python 3.11 or later. On the first run, the required packages (Pillow, numpy, scipy, and rembg depending on the method) are installed automatically.

---

## Appendix (appendix/)

If this is your first time setting up an environment, read the appendix PDFs below in order.

| File   | Contents |
|------|------|
| Appendix A | Getting Started with the Terminal |
| Appendix B | Creating Files with a Text Editor |
| Appendix C | Using Claude.ai Chat |
| Appendix D | Installing Claude Code |
| Appendix E | Basic Usage of Claude Code |
| Appendix F | Installing Python (pyenv) |
| Appendix G | Fixing Ollama Image Generation Errors |

---

## Models Used

| Model | Purpose | License |
|------|------|---------|
| `x/flux2-klein:4b` | Image generation (commercial use) | Apache 2.0 |
| `x/flux2-klein:9b` | Image generation (higher quality, practice only) | Non-commercial |
| `qwen3.5:4b` | Korean → English prompt translation | - |

---

## Author

- **Namki Kim** — AI Engineer at KakaoBank, author of "The MLOps Implementation Guidebook."
- 📧 mlops.study@gmail.com
