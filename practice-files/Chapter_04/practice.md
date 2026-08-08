# Chapter 4 Exercise Files — Creating Prompts with Claude Chat

As you read the book, find the matching section number in this file and copy the commands you need.

---

## 4.1 Getting Started with Claude

```bash
cd ~/book-practice/Chapter04
```


---

## 4.2 Generating Prompts in Chat

### 4.2.2 One Line of Korean → a Finished English Prompt

```bash
ollama run x/flux2-klein:4b "minimalist coffee cup icon, flat vector design, pastel pink and beige color palette, clean simple lines, white background, no shadows, no gradients, no texture, cute modern aesthetic, suitable for digital planner stickers, isolated icon, professional icon design, sharp edges"
```

### 4.2.3 Refining the Prompt Through Conversation with Claude

**Run the revised prompt through Ollama right away.**

```bash
ollama run x/flux2-klein:4b "minimalist coffee cup icon, flat vector design, pastel pink and beige color palette, thin delicate linework, fine detail, small compact icon, white background, no shadows, no gradients, cute modern aesthetic, digital planner sticker style, isolated on white, professional icon design, crisp edges" --width 512 --height 512 --seed 42
```

### 4.2.4 Asking for Several Style Options at Once

**Put the three prompts in a txt file and run them as a batch.**

```bash
mkdir -p prompts
vi prompts/coffee_cup_styles.txt
```

```
minimalist coffee cup line icon, thin outlines only, no fill, monochrome black on white background, clean geometric shapes, suitable for digital planner, flat design
cute watercolor coffee cup illustration, soft pastel colors, hand-painted texture, pink and beige tones, white background, whimsical cozy aesthetic, suitable for sticker sheet
isometric 3D coffee cup icon, clean render, flat shading, soft teal and white colors, minimal shadows, modern professional look, transparent background ready, icon design
```

```bash
~/book-practice/Chapter03/batch_generate.sh prompts/coffee_cup_styles.txt
```

```bash
# Check the generated image (macOS)
# yyyymmdd is the date you ran it, hhmmss the time you ran it
open output_yyyymmdd/minimalist-coffee-cup-line-icon-thin-outlines-only-yyyymmdd-hhmmss.png

# Example
open output_20270101/minimalist-coffee-cup-line-icon-thin-outlines-only-20270101-120000.png
```


---

## 4.4 Prompt Variations and Building a Series

### 4.4.2 Keeping the Style Consistent Across a Series

**Example fixed style keywords (coffee icon pack)**

```
[Fixed style keywords — use in every variation]
flat vector design, pastel pink and beige color palette,
thin clean lines, white background, no shadows, no gradients,
cute modern aesthetic, isolated icon
```

### 4.4.3 Generating a Whole Category's Prompts at Once

**🤖 Claude:**

```
minimalist coffee cup icon, flat vector design, pastel pink and beige color palette, thin clean lines, white background, no shadows, no gradients, cute modern aesthetic, isolated icon
minimalist latte glass icon, flat vector design, pastel pink and beige color palette, thin clean lines, white background, no shadows, no gradients, cute modern aesthetic, isolated icon
minimalist moka pot coffee maker icon, flat vector design, pastel pink and beige color palette, thin clean lines, white background, no shadows, no gradients, cute modern aesthetic, isolated icon
```

**Saving it to a prompt file**

```bash
vi prompts/notion_icon_set.txt
```

```bash
wc -l prompts/notion_icon_set.txt
```

**Generating 30 images with a batch script**

```bash
vi batch_notion_icons.sh
```

```bash
#!/bin/bash
PROMPT_FILE="prompts/notion_icon_set.txt"
OUTPUT_DIR="output_$(date +%Y%m%d)"
mkdir -p "$OUTPUT_DIR"

while IFS= read -r prompt; do
    echo "Generating: $prompt"
    (cd "$OUTPUT_DIR" && ollama run x/flux2-klein:4b "$prompt" < /dev/null)
done < "$PROMPT_FILE"
```

```bash
bash batch_notion_icons.sh
```

```bash
# yyyymmdd is the date you ran it; hhmmss is the time you ran it
open output_yyyymmdd/[first-part-of-prompt-kebab-case]-yyyymmdd-hhmmss.png

# example
open output_20260801/minimalist-coffee-cup-icon-flat-vector-design-20260801-143200.png
```

```bash
# if you ran it on August 1, 2026
ls output_20260801/ | wc -l
```
