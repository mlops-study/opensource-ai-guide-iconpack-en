# Chapter 3 Exercise Files — Writing Prompts and the Korean-to-Image Pipeline

As you read the book, find the matching section number in this file and copy the commands you need.

---

## 3.1 Prompt-Writing Techniques

```bash
cd ~/book-practice/Chapter03
```


---

## 3.2 Korean Input → English Translation → Image Generation

### 3.2.2 Hands-On: The Translation Stage

```bash
ollama run qwen3.5:4b --think=false "You are an expert AI image prompt translator. Convert the following Korean description into a detailed English image generation prompt. Include visual details such as lighting, style, mood, and composition. Output only the English prompt without explanation. Korean: 황금빛 석양이 지는 해변에서 산책하는 커플"
```

### 3.2.4 Hands-On: The Image Generation Stage

```bash
ollama run x/flux2-klein:4b "A couple walking hand in hand on a sandy beach at golden sunset, warm orange and pink sky reflecting on calm ocean waves, silhouette style, romantic atmosphere, soft golden hour lighting, cinematic composition, photorealistic"
```

```bash
open <saved_filename>   # macOS
```

### 3.2.5 Comparing Results: Korean Entered Directly vs. Translated First

**Test input: `복고풍 손으로 그린 글자로 된 '블루 플레이트 스페셜 4.99 달러'가 있는 빈티지 식당 메뉴 보드`**

```bash
# Option A: Korean entered directly
ollama run x/flux2-klein:4b "복고풍 손으로 그린 글자로 된 '블루 플레이트 스페셜 4.99 달러'가 있는 빈티지 식당 메뉴 보드"

# Option B: translated first
ollama run x/flux2-klein:4b "Vintage diner menu board with 'Blue Plate Special \$4.99' in retro hand-painted lettering"
```

```bash
open ./--------499-------20260617-151230.png
```

### 3.2.6 Writing an Automation Script

```bash
vi translate_and_generate.sh
```

```bash
#!/bin/bash
# translate_and_generate.sh — automates Korean input → translation → image generation

# Move to the practice folder (created automatically if missing)
mkdir -p ~/book-practice/Chapter03
cd ~/book-practice/Chapter03

if [ -z "$1" ]; then
    echo "Usage: ./translate_and_generate.sh 'Korean prompt'"
    exit 1
fi

KOREAN_INPUT="$1"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
PROMPT_LOG="prompts.log"

echo "▶ Translating..."
ENGLISH_PROMPT=$(ollama run qwen3.5:4b --think=false \
    "You are an expert AI image prompt translator. Convert the following Korean description into a detailed English image generation prompt. Include visual details such as lighting, style, mood, and composition. Output only the English prompt without explanation. Korean: ${KOREAN_INPUT}")

echo "▶ English prompt: ${ENGLISH_PROMPT}"

# Record the translation in prompts.log
echo "[${TIMESTAMP}]" >> "${PROMPT_LOG}"
echo "  Korean: ${KOREAN_INPUT}" >> "${PROMPT_LOG}"
echo "  English: ${ENGLISH_PROMPT}" >> "${PROMPT_LOG}"
echo "" >> "${PROMPT_LOG}"

echo "▶ Generating image..."
ollama run x/flux2-klein:4b "${ENGLISH_PROMPT}"
# The image is saved automatically to ~/book-practice/Chapter03

echo "✅ Done — image and prompt log saved to ~/book-practice/Chapter03"
```

```bash
chmod +x translate_and_generate.sh
```

```bash
./translate_and_generate.sh "황금빛 석양이 지는 해변의 커플"
```

```bash
cat prompts.log
```

```bash
vi translate_and_generate.py
```

```python
import subprocess
import sys
import os
from datetime import datetime

TRANSLATE_PROMPT = (
    "You are an expert AI image prompt translator. "
    "Convert the following Korean description into a detailed English image generation prompt. "
    "Include visual details such as lighting, style, mood, and composition. "
    "Output only the English prompt without explanation. Korean: "
)

SAVE_DIR = os.path.expanduser("~/book-practice/Chapter03")
PROMPT_LOG = os.path.join(SAVE_DIR, "prompts.log")

def setup():
    os.makedirs(SAVE_DIR, exist_ok=True)
    os.chdir(SAVE_DIR)

def translate(korean_text):
    result = subprocess.run(
        ["ollama", "run", "qwen3.5:4b", "--think=false", TRANSLATE_PROMPT + korean_text],
        capture_output=True, text=True
    )
    return result.stdout.strip()

def generate_image(english_prompt):
    subprocess.run(
        ["ollama", "run", "x/flux2-klein:4b", english_prompt]
    )
    # The image is saved automatically to ~/book-practice/Chapter03

def save_prompt(korean_text, english_prompt):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    with open(PROMPT_LOG, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}]\n")
        f.write(f"  Korean: {korean_text}\n")
        f.write(f"  English: {english_prompt}\n\n")

def main():
    if len(sys.argv) < 2:
        print("Usage: python translate_and_generate.py 'Korean prompt'")
        sys.exit(1)

    setup()

    korean_input = sys.argv[1]

    print("▶ Translating...")
    english_prompt = translate(korean_input)
    print(f"▶ English prompt: {english_prompt}")

    save_prompt(korean_input, english_prompt)

    print("▶ Generating image...")
    generate_image(english_prompt)

    print("✅ Done — image and prompt log saved to ~/book-practice/Chapter03")

if __name__ == "__main__":
    main()
```

```bash
python translate_and_generate.py "황금빛 석양이 지는 해변의 커플"
```

```bash
# Example: generating several images in one batch
for desc in "황금빛 석양 해변" "눈 덮인 산속 오두막" "봄날 꽃밭의 강아지"; do
    ./translate_and_generate.sh "$desc"
done
```


---

## 3.3 Managing Your Prompt Library

### 3.3.1 The Prompt Library Folder Structure

```bash
cd ~/book-practice/Chapter03
mkdir -p prompts/{landscapes,portraits,products,characters,templates}
```

### 3.3.3 Managing Files by Category

```markdown
# [Category name] prompts

## [Subject name]
[Finished English prompt]

## [Another subject]
[Finished English prompt]

---
Last updated: YYYY-MM
Average success rate: XX%
Recommended uses: [product types]
```

```bash
vi prompts/landscapes/sunset.md
```

```markdown
# Sunset landscape prompts

## Beach sunset
A dramatic beach sunset with golden and pink sky, calm waves reflecting warm light, silhouettes of palm trees, cinematic composition, photorealistic

## Mountain sunset
A majestic mountain range at sunset, golden hour lighting, misty valleys, pine trees in the foreground, wide angle, photorealistic, highly detailed

## City sunset
A city skyline at sunset, warm orange glow reflecting off glass buildings, silhouette of the city, dramatic clouds, cinematic

## Field sunset
A golden wheat field at sunset, warm light, gentle breeze visible in the grass, dramatic sky with clouds, wide angle, photorealistic

---
Last updated: 2026-08
Average success rate: 95%
Recommended uses: posters, background images, calendar products
```

```bash
vi prompts/characters/anime.md
```

```markdown
# Anime character prompts

## Cute girl character
A cute anime girl with pastel pink hair, big sparkly eyes, wearing a white summer dress, soft watercolor illustration style, clean white background, sticker design, simple linework

## Fantasy warrior character
A fantasy anime warrior with silver armor and a blue glowing sword, dynamic action pose, detailed digital illustration, clean white background, full body character design

## Chibi-style character
A chibi-style character with an oversized head and tiny body, cheerful expression, pastel colors, simple clean linework, white background, cute sticker design

## Animal character
A cute cartoon fox with big round eyes, wearing a tiny scarf, soft pastel colors, flat illustration style, clean white background, sticker design

---
Last updated: 2026-09
Average success rate: 88%
Recommended uses: stickers, emoticons, character merchandise
```

```bash
vi prompts/products/food.md
```

```markdown
# Food and drink prompts

## Cafe latte
A steaming cup of latte art on a rustic wooden table, soft morning light from the side, cozy cafe atmosphere, top-down view, photorealistic, food photography

## Chocolate cake
A slice of rich chocolate cake topped with fresh berries on a white ceramic plate, dramatic side lighting, close-up, food photography style, photorealistic

## Tropical fruit
Assorted tropical fruits neatly arranged on a clean white background, vibrant colors, top-down flat lay, commercial food photography, photorealistic

## Macarons
Pastel-colored macarons stacked on a marble surface, soft natural light, elegant composition, close-up, food photography, photorealistic

---
Last updated: 2026-09
Average success rate: 90%
Recommended uses: blog thumbnails, social media content, recipe posters
```

```bash
touch prompts/portraits/lifestyle.md
touch prompts/templates/base_photo.md
```

### 3.3.4 Tracking Prompt Versions

```bash
vi prompts/products/coffee_mug.md
```

```markdown
# Product photo — coffee mug prompts

## v3 (in use)
A minimalist white ceramic coffee mug on a rustic wooden table, steam rising gently, soft morning light from the left, shallow depth of field, bokeh background, photorealistic, highly detailed, professional product photography

## v2
A white ceramic coffee mug on a wooden table, morning light, bokeh background, photorealistic
→ Why it changed: added steam and a light direction to improve the mood

## v1
A coffee mug on a table, photorealistic
→ Why it changed: too short, results were random; subject and background needed specifics

---
Version history: v1(2026-07) → v2(2026-08) → v3(2026-09)
```

### 3.3.5 Turning Prompts into Templates

```bash
vi prompts/templates/base_photo.md
```

```markdown
# Base photo template (photorealistic)

## Structure
{SUBJECT}, {CONTEXT}, soft natural lighting, shallow depth of field, bokeh background, photorealistic, highly detailed, professional photography

## Variables
- {SUBJECT}: the main subject (e.g. a white ceramic coffee mug)
- {CONTEXT}: the setting or situation (e.g. on a rustic wooden table)

## Examples
- a white ceramic coffee mug, on a rustic wooden table
- a red rose in full bloom, on a white marble surface
- a vintage leather wallet, next to car keys on a dark wooden desk

## Fixed keywords (do not change)
soft natural lighting, shallow depth of field, bokeh background, photorealistic, highly detailed, professional photography
```

### 3.3.6 Putting It to Work: Batch Generation

```bash
cd ~/book-practice/Chapter03
```

**Step 2: Create `prompts/batch_list.txt`**

```bash
vi prompts/batch_list.txt
```

```
A dramatic beach sunset with golden and pink sky, calm waves reflecting warm light, silhouettes of palm trees, cinematic composition, photorealistic
A majestic mountain range at sunset, golden hour lighting, misty valleys, pine trees in the foreground, wide angle, photorealistic, highly detailed
A city skyline at sunset, warm orange glow reflecting off glass buildings, silhouette of the city, dramatic clouds, cinematic
A cozy wooden cabin in snowy mountains, warm light, winter night, photorealistic
A golden wheat field at sunset, dramatic sky, wide angle, photorealistic
```

**Step 3: Create the batch generation script**

```bash
vi batch_generate.sh
```

```bash
#!/bin/bash
# batch_generate.sh — generate images in bulk from a list of prompts

PROMPT_FILE="${1:-prompts/batch_list.txt}"
OUTPUT_DIR="output_$(date +%Y%m%d)"
COUNT=1

mkdir -p "$OUTPUT_DIR"

echo "▶ Starting batch generation: $(wc -l < "$PROMPT_FILE") prompts"

while IFS= read -r prompt; do
    [ -z "$prompt" ] && continue   # skip blank lines

    echo "▶ [${COUNT}] generating: ${prompt:0:60}..."
    (cd "$OUTPUT_DIR" && ollama run x/flux2-klein:4b "$prompt" < /dev/null)

    COUNT=$((COUNT + 1))
done < "$PROMPT_FILE"

echo "✅ Done: $((COUNT-1)) images saved to ${OUTPUT_DIR}/"
```

**Step 4: Make it executable and run it**

```bash
chmod +x batch_generate.sh
./batch_generate.sh prompts/batch_list.txt
```

**Creating `prompts/subjects_photo.txt`**

```bash
vi prompts/subjects_photo.txt
```

```
a white ceramic coffee mug, on a rustic wooden table
a red rose in full bloom, on a white marble surface
a vintage leather wallet, next to car keys on a dark wooden desk
a fresh green apple, on a kitchen counter
a small succulent plant, in a terracotta pot on a windowsill
```

**Creating the `template_batch.sh` script**

```bash
vi template_batch.sh
```

```bash
#!/bin/bash
# template_batch.sh — generate images in bulk from a template plus a list of subjects

SUBJECTS_FILE="${1:-prompts/subjects_photo.txt}"
OUTPUT_DIR="output_template_$(date +%Y%m%d)"
COUNT=1

# fixed keywords from the base_photo.md template
FIXED="soft natural lighting, shallow depth of field, bokeh background, photorealistic, highly detailed, professional photography"

mkdir -p "$OUTPUT_DIR"

echo "▶ Starting template-based batch generation"
echo "  template: base_photo"
echo "  images to generate: $(wc -l < "$SUBJECTS_FILE")"
echo ""

while IFS= read -r subject; do
    [ -z "$subject" ] && continue

    # join the subject with the template's fixed keywords into a finished prompt
    PROMPT="${subject}, ${FIXED}"

    echo "▶ [${COUNT}] subject: ${subject}"
    (cd "$OUTPUT_DIR" && ollama run x/flux2-klein:4b "$PROMPT" < /dev/null)

    COUNT=$((COUNT + 1))
done < "$SUBJECTS_FILE"

echo "✅ Done: $((COUNT-1)) images saved to ${OUTPUT_DIR}/"
```

```bash
chmod +x template_batch.sh
./template_batch.sh prompts/subjects_photo.txt
```

**Creating `prompts/seed_prompt.txt`**

```bash
vi prompts/seed_prompt.txt
```

```
A minimalist white ceramic coffee mug on a rustic wooden table, steam rising gently, soft morning light from the left, shallow depth of field, bokeh background, photorealistic, highly detailed, professional product photography
```

**Creating `prompts/seeds.txt`**

```bash
vi prompts/seeds.txt
```

```
42
123
456
789
1234
```

**Creating the `seed_batch.sh` script**

```bash
vi seed_batch.sh
```

```bash
#!/bin/bash
# seed_batch.sh — generate images in bulk from one prompt across several seeds

PROMPT_FILE="${1:-prompts/seed_prompt.txt}"
SEEDS_FILE="${2:-prompts/seeds.txt}"
OUTPUT_DIR="output_seed_$(date +%Y%m%d)"
COUNT=1

PROMPT=$(cat "$PROMPT_FILE")

mkdir -p "$OUTPUT_DIR"

echo "▶ Starting seed batch generation"
echo "  prompt: ${PROMPT:0:60}..."
echo "  images to generate: $(wc -l < "$SEEDS_FILE")"
echo ""

while IFS= read -r seed; do
    [ -z "$seed" ] && continue

    echo "▶ [${COUNT}] generating with seed ${seed}..."
    (cd "$OUTPUT_DIR" && ollama run x/flux2-klein:4b --seed "$seed" "$PROMPT" < /dev/null)

    COUNT=$((COUNT + 1))
done < "$SEEDS_FILE"

echo "✅ Done: $((COUNT-1)) images saved to ${OUTPUT_DIR}/"
```

**Make it executable and run it**

```bash
chmod +x seed_batch.sh
./seed_batch.sh prompts/seed_prompt.txt prompts/seeds.txt
```
