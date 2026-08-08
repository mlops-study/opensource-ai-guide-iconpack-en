# Chapter 1 Exercise Files — Setting Up Ollama and Generating Your First Image

As you read the book, find the matching section number in this file and copy the commands you need.

---

## 1.2 Installing and Configuring Ollama

### 1.2.2 Downloading and Installing Ollama

```bash
brew install ollama
```

### 1.2.3 Verifying the Installation

```bash
ollama --version
```

```bash
ollama list
```

### 1.2.4 Downloading Your First Model

```bash
ollama pull llama3.2:1b
```

```bash
ollama list
```

```bash
ollama run llama3.2:1b "Hello"
```

### 1.2.5 Starting and Stopping the Ollama Service

```bash
# Start the server (runs in this window; press Ctrl+C to stop)
ollama serve

# Start in the background (if installed via Homebrew)
brew services start ollama

# Stop
brew services stop ollama

# Check status
brew services info ollama
```


---

## 1.3 The Image Generation Models (flux2-klein 4b / 9b)

### 1.3.7 Downloading Both Models

```bash
# For commercial use (Apache 2.0)
ollama pull x/flux2-klein:4b

# For high-quality practice (non-commercial)
ollama pull x/flux2-klein:9b
```

```bash
ollama list
```


---

## 1.4 The Translation Model (qwen3.5)

### 1.4.3 Downloading the Model

```bash
ollama pull qwen3.5:4b
```

```bash
ollama list
```

### 1.4.4 Testing Translation Quality

```bash
ollama run qwen3.5:4b --think=false "Translate the following sentence into English: 황금빛 석양이 지는 해변에서 산책하는 커플"
```

```bash
ollama run qwen3.5:4b "Translate the following sentence into English: 황금빛 석양이 지는 해변에서 산책하는 커플"
```

### 1.4.5 Translation Optimized for Image Generation

```bash
ollama run qwen3.5:4b --think=false "You are an AI image prompt translator. Convert Korean descriptions into detailed English prompts optimized for image generation. Include visual details like lighting, style, mood, and composition. Korean input: 조용한 카페 분위기"
```


---

## 1.5 Generating Your First Image

### 1.5.1 Running It Directly in the Terminal

```bash
ollama run x/flux2-klein:4b "prompt"
```

```bash
mkdir -p ~/book-practice/Chapter01 ~/book-practice/Chapter02 ~/book-practice/Chapter03 ~/book-practice/Chapter04 ~/book-practice/Chapter05 ~/book-practice/Chapter06 ~/book-practice/Chapter07
cd ~/book-practice/Chapter01
```

```bash
ollama run x/flux2-klein:4b --width 256 --height 256 --seed 42 "A serene beach at sunset, golden light reflecting on calm waves, photorealistic"
```

### 1.5.2 Checking the Generated Image

```bash
ollama run x/flux2-klein:4b "A serene beach at sunset, golden light, photorealistic"
```

```bash
ls -lh
```

### 1.5.3 Reviewing the Result and Judging Quality

```bash
open <saved_filename>   # macOS (Apple Silicon only)
```

### 1.5.4 Improving Results by Revising the Prompt

**First attempt — a prompt that's too short**

```bash
ollama run x/flux2-klein:4b "a cat on a table"
```

**Second attempt — adding style and mood**

```bash
ollama run x/flux2-klein:4b "a cute orange cat sitting on a wooden table, soft natural lighting, bokeh background, photorealistic"
```

**Third attempt — adding quality keywords**

```bash
ollama run x/flux2-klein:4b "a cute orange tabby cat sitting on a rustic wooden table, soft window light from the left, shallow depth of field, bokeh background, photorealistic, highly detailed"
```

### 1.5.5 Checking Generation Time and System Load

```bash
time ollama run x/flux2-klein:4b "A serene beach at sunset, photorealistic"
```

```bash
# macOS / Windows
top
```
