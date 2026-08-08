# Chapter 2 Exercise Files — Mastering Image Parameters — Size, Quality, Reproducibility, and Removal

As you read the book, find the matching section number in this file and copy the commands you need.

---

## 2.1 What Image Generation Flags Are

```bash
cd ~/book-practice/Chapter02
```

### 2.1.1 Checking the Flag List Yourself with `ollama run --help`

```bash
ollama run --help
```

### 2.1.2 The Five Flags at a Glance

```bash
# Basic form
ollama run x/flux2-klein:4b --flag value "prompt"

# Example: generate at 1024x1024
ollama run x/flux2-klein:4b --width 1024 --height 1024 "a minimalist coffee mug icon"
```


---

## 2.2 Setting Resolution — `--width` / `--height`

### 2.2.3 Exercise: Comparing Resolutions with the Same Prompt

**① 512×512 — for a quick draft**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 \
  "a minimalist coffee mug icon, flat design, pastel colors, white background"
```

**② 768×1024 — portrait (posters, people)**

```bash
ollama run x/flux2-klein:4b --width 768 --height 1024 \
  "a minimalist coffee mug icon, flat design, pastel colors, white background"
```

**③ 1280×720 — landscape (backgrounds, thumbnails)**

```bash
ollama run x/flux2-klein:4b --width 1280 --height 720 \
  "a minimalist coffee mug icon, flat design, pastel colors, white background"
```


---

## 2.3 Adjusting Generation Quality — `--steps`

### 2.3.3 Exercise: Comparing Steps 2 / 4 / 8

**① Steps 2 — a quick draft check**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 --steps 2 \
  "a product photo of a coffee mug on a wooden table, soft lighting, photorealistic"
```

**② Steps 4 — the default (recommended)**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 --steps 4 \
  "a product photo of a coffee mug on a wooden table, soft lighting, photorealistic"
```

**③ Steps 8 — more detail**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 --steps 8 \
  "a product photo of a coffee mug on a wooden table, soft lighting, photorealistic"
```


---

## 2.4 Reproducing Results — `--seed`

### 2.4.1 What Is a Seed?

```bash
# Failed reproduction — same seed, different size
ollama run x/flux2-klein:4b --seed 42 --width 256 --height 256 "a cute cat"
ollama run x/flux2-klein:4b --seed 42 --width 512 --height 512 "a cute cat"
# → the two images are different
```

### 2.4.2 Hands-On: No Seed vs. Fixed Seed

**① Running twice with no seed — the results differ**

```bash
# First run
ollama run x/flux2-klein:4b --width 512 --height 512 \
  "a cute cat wearing a hat, cartoon style"

# Second run (same command)
ollama run x/flux2-klein:4b --width 512 --height 512 \
  "a cute cat wearing a hat, cartoon style"
```

**② Fixed seed — the results are identical**

```bash
# First run with seed 42
ollama run x/flux2-klein:4b --width 512 --height 512 --seed 42 \
  "a cute cat wearing a hat, cartoon style"

# Second run with seed 42
ollama run x/flux2-klein:4b --width 512 --height 512 --seed 42 \
  "a cute cat wearing a hat, cartoon style"
```

### 2.4.3 Finding and Recording the Seed of an Image You Like

```bash
# Exploring by changing the seed
ollama run x/flux2-klein:4b --seed 100 "a pastel icon of a coffee cup, flat design"
ollama run x/flux2-klein:4b --seed 200 "a pastel icon of a coffee cup, flat design"
ollama run x/flux2-klein:4b --seed 300 "a pastel icon of a coffee cup, flat design"
```

### 2.4.4 Exploring Different Results from the Same Prompt by Changing the Seed

```bash
# Exploring variations by changing the seed
ollama run x/flux2-klein:4b --seed 42 \
  "a minimalist logo of a coffee shop, modern design"

ollama run x/flux2-klein:4b --seed 1234 \
  "a minimalist logo of a coffee shop, modern design"

ollama run x/flux2-klein:4b --seed 5678 \
  "a minimalist logo of a coffee shop, modern design"
```

### 2.4.5 A Seed Strategy — Fix the Seed to Control Variables While Refining a Prompt

```bash
# Fixed seed + prompt A
ollama run x/flux2-klein:4b --seed 42 \
  "a coffee mug, white background"

# Same seed + prompt B (keywords added)
ollama run x/flux2-klein:4b --seed 42 \
  "a coffee mug, white background, soft shadow, product photo style"
```


---

## 2.5 Removing Unwanted Elements — `--negative`

### 2.5.1 What Is a Negative Prompt?

```bash
# Basic form
ollama run x/flux2-klein:4b \
  --negative "element to exclude 1, element to exclude 2" \
  "the image prompt you want"
```

### 2.5.2 Exercise: Comparing Results With and Without a Negative Prompt

**① Generating without a negative prompt**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 \
  --seed 42 \
  "a product photo of a white sneaker on a clean surface, logo"
```

**② Generating with a negative prompt added (same seed)**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 \
  --seed 42 \
  --negative "blurry, low quality, text, watermark, logo" \
  "a product photo of a white sneaker on a clean surface"
```

### 2.5.4 Example Negative Combinations for Commercial Images

**For icons and stickers (aiming for a transparent background)**

```bash
ollama run x/flux2-klein:4b --width 512 --height 512 \
  --negative "blurry, low quality, text, watermark, dark background, gradient background" \
  "a minimalist coffee cup icon, flat design, white background"
```

**For product photos (a clean background)**

```bash
ollama run x/flux2-klein:4b --width 1024 --height 1024 \
  --negative "blurry, low quality, text, watermark, cluttered background, shadows" \
  "a product photo of a ceramic mug, white studio background, soft lighting"
```

**For landscape and background images (no people, no text)**

```bash
ollama run x/flux2-klein:4b --width 1280 --height 720 \
  --negative "people, text, watermark, blurry, dark" \
  "a peaceful forest path in autumn, golden light, cinematic"
```


---

## 2.6 Combining Flags in Practice

### 2.6.1 Example: Size + Steps + Seed

```bash
# 1024×1024, steps 4, seed 42
ollama run x/flux2-klein:4b \
  --width 1024 \
  --height 1024 \
  --steps 4 \
  --seed 42 \
  "a minimalist coffee mug icon, flat design, pastel pink, white background"
```

### 2.6.2 A Command Using Every Flag

```bash
# all flags combined
ollama run x/flux2-klein:4b \
  --width 1024 \
  --height 1024 \
  --steps 4 \
  --seed 100 \
  --negative "blurry, low quality, text, watermark, dark background" \
  "a product photo of a black smartphone on a white surface, studio lighting"
```

### 2.6.3 Changing the Size with `/set` in Interactive Mode

```bash
# enter interactive mode
ollama run x/flux2-klein:4b
```

```
>>> /set width 512
>>> /set height 512
>>> a minimalist coffee cup icon, flat design, white background
>>> a minimalist tea pot icon, flat design, white background
>>> a minimalist croissant icon, flat design, white background
```
