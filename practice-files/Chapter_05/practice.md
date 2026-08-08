# Chapter 5 Exercise Files — Automating Image Generation with Claude Code

As you read the book, find the matching section number in this file and copy the commands you need.

---

## 5.1 Getting Started with Claude Code

```bash
cd ~/book-practice/Chapter05
```

### 5.1.1 Meet Claude Code — and Get Ready

```bash
claude --version     # A version number means you're ready
claude               # Run it from ~/book-practice/Chapter05
```


---

## 5.2 Connecting Claude Code to Ollama (MCP Setup)

### 5.2.2 Installing ollama-mcp

```bash
cd ~/book-practice/Chapter05
claude
```

```
> Install the ollama-mcp package.
```

### 5.2.3 Registering the MCP Server with Claude Code

```
> Register the ollama-mcp I installed as an MCP server.
```

```
> /exit
```

```bash
claude
```

### 5.2.4 Verifying the Connection

```
> Show me the models installed in Ollama.
```

### 5.2.5 Common Errors and How to Fix Them

```
> Ollama won't connect.
```

```
> I'm getting an error saying it can't find the MCP server.
```

```
> It's connected, but the model list is empty.
```

```
> Yes, download it.
```


---

## 5.3 Running the Full Pipeline from Claude Code

### 5.3.2 Translation + Generation + Saving in a Single Exchange

**Start Claude Code from your project folder.**

```bash
cd ~/book-practice/Chapter05
claude
```

**🧑 My input:**

```
> 파스텔 감성 커피잔 미니멀 아이콘 이미지를 만들어줘. (Make me a pastel-toned, minimalist coffee cup icon image.)
Translate it into an English prompt with qwen3.5:4b,
generate the image with flux2-klein:4b,
and save it as images/coffee_icon_001.png.
```

### 5.3.3 Checking the Result Right There in Claude Code

```
> Check that the image I just generated saved properly, and tell me its file size.
```

### 5.3.4 How Claude Code Fixes Errors on Its Own

**🧑 My input:**

```
> 파스텔 감성 커피잔 미니멀 아이콘 이미지를 만들어줘.
```

**🧑 My input:**

```
> Fix it.
```

**🧑 My input:**

```
> Fix it.
```


---

## 5.4 Managing Your Prompt Library with Claude Code

### 5.4.1 Adding Categories for Selling Icons

**Start Claude Code from your project folder.**

```bash
cd ~/book-practice/Chapter05
cp ../Chapter04/prompts/coffee_cup_styles.txt ./
claude
```

```
> Add categories for selling icons inside the prompts/ folder.
  Create icons, clipart, and wallpapers folders,
  and add a README.md inside each one.
```

### 5.4.2 Organizing and Sorting Existing Prompt Files with Claude Code

```
> Sort the prompts in prompts/coffee_cup_styles.txt by subject
  and save them into the icons/, clipart/, and wallpapers/ folders.
  Generate each filename from the subject in its content.
```

### 5.4.3 Adding New Prompts and Tracking Versions

```
> Save the coffee cup icon prompt I just generated
  to prompts/icons/coffee_cup_v1.md.
  Also record the model used, the generation date, and a quality rating (A/B/C).
```

```markdown
---
model: x/flux2-klein:4b
date: 2026-06-07
quality: A
---

# Coffee Cup Icon (Minimal Pastel)

minimalist coffee cup icon, flat vector design, pastel pink and beige palette,
thin clean lines, white background, no shadows, no gradients,
cute modern aesthetic, isolated icon

## Notes
For an Etsy icon pack. Plan to generate a 10-piece set in pastel pink.
```

### 5.4.4 Searching and Browsing Prompts in the Library

```
> Find the prompt files in the prompts/ folder that contain both
  "pastel" and "icon," and show me the list.
```

```
> Generate 3 images with the prompt at prompts/icons/coffee_cup_v1.md
  and save them to images/.
```

### 5.4.5 The Limits of Library Management — When You Need a Skill

```
> Generate an image with prompts/icons/coffee_cup_v1.md and save it to images/.
```


---

## 5.5 Building Your Own Skill

### 5.5.4 Writing and Registering the Skill File

**Start Claude Code from your project folder.**

```bash
cd ~/book-practice/Chapter05
claude
```

**🧑 My input:**

```
> Create the file ~/.claude/skills/generate-image/SKILL.md.
Write it with the content below.

---
name: generate-image
description: Generate an image from a Korean idea (translate → flux2-klein → save + save to the prompt library)
---

## Role
Take a Korean image idea, translate it into English with qwen3.5:4b, then generate and save an
image with flux2-klein:4b. Record the English prompt used in prompts/icons/.

## Execution flow

1. Extract the Korean idea text from the user's input.
2. Translate it into an English prompt with ollama run qwen3.5:4b --think=false.
   - Translation instruction: "Translate this into an English prompt for image generation.
     Convert the Korean description into English keywords only. Output only the prompt,
     with no extra explanation."
3. Create the images/ folder if it does not exist.
4. Decide the filename based on a timestamp. (e.g. image_20260607_143200.png)
5. Generate the image through the ollama REST API and save it under that filename.
   - The `ollama run` CLI cannot be used with image generation models. The result is not
     written to stdout, so an empty file gets saved.
   - Always use the REST API. The response JSON carries the result as base64 in the `image` field.
   - Example command:
     ```bash
     curl -s http://localhost:11434/api/generate \
       -d '{"model":"x/flux2-klein:4b","prompt":"<English prompt>","stream":false,"options":{"seed":42}}' \
       | python3 -c "
     import sys,json,base64
     d=json.load(sys.stdin)
     open('<output path>.png','wb').write(base64.b64decode(d['image']))
     "
     ```
6. Create the prompts/icons/ folder if it does not exist.
7. Save the following to prompts/icons/YYYYMMDD_HHMMSS.md.
   - Front matter: date, model, image path
   - Body: the Korean idea title, the English prompt
8. Print a completion message along with the image path and the prompt file path, both in bold.

## Response style
Report progress briefly at each step. When it's done, show both paths in bold.
```

**🤖 What Claude Code does:**

```
Creating the ~/.claude/skills/generate-image/ folder...
Writing the SKILL.md file...

✓ The file has been created.
  Location: ~/.claude/skills/generate-image/SKILL.md
```

**Confirming the skill is registered:**

```
> Check that the generate-image skill file was created correctly.
```

**Restart Claude Code.**

```
> /exit
```

```bash
claude
```

### 5.5.5 Generating an Image from a Single Line — `/generate-image "Korean description"`

```
> /generate-image "파스텔 커피잔 아이콘, 미니멀 플랫 디자인"
```

```
> Check the image.
```

### 5.5.6 Checking and Reusing Saved Prompts

**Contents of `prompts/icons/20260613_143200.md`:**

```markdown
---
date: 2026-06-13
model: x/flux2-klein:4b
image: images/image_20260613_143200.png
---

# 파스텔 커피잔 아이콘, 미니멀 플랫 디자인

minimalist coffee cup icon, flat vector design, pastel pink tones, white background, clean lines, no shadows
```

```
> Show me the list of prompt files saved in prompts/icons/.
```

```
> Generate 3 more images with the prompt at prompts/icons/20260613_143200.md.
```

### 5.5.7 Reusing the Skill in a Project and Hooking It into CLAUDE.md

```
> Remember the /generate-image skill in CLAUDE.md.
```


---

## 5.6 Taking the Skill Further

### 5.6.1 Adding Style Options (the `--style` and `--mood` parameters)

**🧑 My input:**

```
> Update the file ~/.claude/skills/generate-image/SKILL.md with the content below.

---
name: generate-image
description: Generate an image from a Korean idea (translate → flux2-klein → save), with style and batch options
---

## Role
Take a Korean image idea, translate it into English, and generate and save an image with flux2-klein:4b.
Supports style, mood, and count options. The generated prompt is always saved to prompts/icons/.

## Parameters

- --style [minimal|watercolor|3d|anime|photo]: image style (default: minimal)
- --mood [pastel|dark|vibrant|muted]: colors and mood (default: pastel)
- --count N: number of images to generate (default: 1, max: 20)

## Extra keywords by style

- minimal: "flat vector design, thin clean lines, no gradients, white background"
- watercolor: "watercolor illustration, soft brush strokes, transparent washes, hand-painted"
- 3d: "isometric 3D render, soft shadows, flat shading, clean geometry"
- anime: "anime illustration, cel shading, clean linework, vibrant colors"
- photo: "photorealistic, DSLR photo, sharp focus, natural lighting"

## Execution flow

1. Extract the subject and the parameters from the user's input.
2. Assemble the extra keywords that match the style and mood parameters.
3. Translate the subject into English with qwen3.5:4b and combine it with the style keywords.
4. Create the images/ folder if it does not exist.
5. Generate images sequentially with flux2-klein:4b, as many as --count specifies.
6. Save each file in the format timestamp_index.png.
7. Save the prompt to prompts/icons/YYYYMMDD_HHMMSS.md.
   - Front matter: date, model, style, mood, image path
   - Body: the Korean idea title, the English prompt
8. Print a summary of the results and the path to the prompt file.

## Response style
Report progress briefly at each step. When it's done, print the list of generated files and the prompt path.
```

```
> /exit
```

```bash
claude
```

### 5.6.2 Adding a Batch Option (`--count N`)

```
> /generate-image "파스텔 커피잔 아이콘" --count 5
```

### 5.6.3 Keeping the Style Consistent with Auto-Saved Prompts

```markdown
---
date: 2026-06-13
model: x/flux2-klein:4b
style: minimal
mood: pastel
image: images/image_20260613_1432_01.png
---

# 파스텔 커피잔 아이콘

minimalist coffee cup icon, flat vector design, pastel pink and beige palette,
thin clean lines, white background, no shadows, cute modern aesthetic
```

```
> Make 3 more images using the settings in prompts/icons/20260613_143200.md.
```


---

## 5.7 Hands-On 1: Creating Ten Product Images

### 5.7.1 Product Concept Planning — Brainstorming Ideas with Claude

```
> Plan a "café-aesthetic Notion icon pack" to sell on Etsy.
  Organize a list of 10 images, a shared style, target customer, and a recommended selling price.
```

### 5.7.2 Batch-Generating Ten Images with the Skill

```
> /generate-image "카페 감성 커피잔 미니멀 아이콘" --style minimal --mood pastel
```

```
> For each of the 9 subjects below, generate 1 image with the /generate-image skill.
  Use --style minimal --mood pastel for all of them.
  라떼 글라스, 모카포트, 핸드드립 포트, 커피원두 봉투,
  에스프레소잔, 아이스 아메리카노, 커피그라인더, 마카롱, 케이크 한 조각
```

### 5.7.3 Sorting the Output and Judging Quality

```
> Show me the images in the images/ folder as a list.
  Show the filename and file size together.
```

```
> I don't like images/image_20260613_1432_03.png.
  Find the moka pot prompt in prompts/icons/ and make 2 more with --style minimal --mood pastel.
```


---

## 5.8 Hands-On 2: Leave Claude Working While You Do Something Else

### 5.8.1 Getting Ready Before You Step Away

**① Disable sleep mode**

```bash
caffeinate -i &
```

### 5.8.2 Giving Claude Code a Bulk Job

```
> For each of the 30 subjects below, generate 1 image with the /generate-image skill.
  Use --style minimal --mood pastel for all of them.
  When the job is done, tell me the total number of images generated.

  커피잔, 라떼잔, 모카포트, 핸드드립 포트, 에스프레소잔,
  아이스 아메리카노, 아이스 라떼, 카페모카, 카푸치노, 플랫화이트,
  커피원두 봉투, 커피그라인더, 커피드리퍼, 커피 필터, 커피 스케일,
  마카롱, 케이크 한 조각, 크루아상, 머핀, 스콘,
  커피책, 독서 노트, 펜, 안경, 북마크,
  화분 (작은 선인장), 캔들, 향수 병, 달 모양 오너먼트, 별 모양 오너먼트
```

### 5.8.3 Checking the Results When You Return

```
> How many files are in the images/ folder? Show me the file list too.
```

```
> How many files are in the prompts/icons/ folder?
```

### 5.8.4 Picking Up Where It Stopped

```
> How many files are in the images/ folder?
```

```
> Continue generating with the 20 subjects below.
  Use --style minimal --mood pastel for all of them.

  커피원두 봉투, 커피그라인더, 커피드리퍼, 커피 필터, 커피 스케일,
  마카롱, 케이크 한 조각, 크루아상, 머핀, 스콘,
  커피책, 독서 노트, 펜, 안경, 북마크,
  화분 (작은 선인장), 캔들, 향수 병, 달 모양 오너먼트, 별 모양 오너먼트
```
