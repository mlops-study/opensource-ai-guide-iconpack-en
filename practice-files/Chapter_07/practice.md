# Chapter 7 Exercise Files — Turning AI Images into Income — A Complete Guide to Selling Platforms

As you read the book, find the matching section number in this file and copy the commands you need.

---

## 7.6 Hands-On: From Your First Etsy Icon Pack Listing to Your First Sale

```bash
cd ~/book-practice/Chapter07
```

### 7.6.2 Batch-Generating 30-50 Icons with the Chapter 5 Skill

```bash
claude
```

```
> 카페 감성 미니멀 아이콘팩 30종을 만들 거야.
  /generate-image 스킬로 아래 주제 목록 각각 이미지 1장씩 생성해줘.
  스타일: 미니멀 플랫 벡터, 파스텔 핑크·베이지, 흰 배경, 투명 배경용.

  커피잔, 라떼잔, 모카포트, 핸드드립포트, 에스프레소잔,
  아이스커피, 커피원두봉투, 커피그라인더, 텀블러, 머그컵,
  마카롱, 크로와상, 베이글, 도넛, 케이크한조각,
  화분, 초, 향수병, 책, 노트,
  형광펜, 스티커, 클립, 가위, 테이프,
  하트, 별, 구름, 리본, 체크마크
```

### 7.6.3 Selection, Post-Processing, and ZIP Packaging

**① Selecting the images**

```
> images/ 폴더에 생성된 이미지들을 목록으로 보여줘.
  품질 확인용으로 파일 크기도 같이 보여줘.
```

**③ ZIP packaging**

```bash
mkdir -p cafe-icon-pack/icons
# Move the 30 background-removed PNGs into the icons/ folder
# Write README.txt and add it to the same folder

zip -r cafe-icon-pack-v1.zip cafe-icon-pack/
```

```
> images/ 폴더의 PNG 파일들을 cafe-icon-pack/icons/ 폴더로 복사하고,
  README.txt를 작성해서 cafe-icon-pack/ 폴더에 넣은 다음
  cafe-icon-pack-v1.zip으로 패키징해줘.
```


---

## 7.7 Maximizing Your Revenue

### 7.7.2 Bulk Generation with Claude Code + Automatic Organizing

**Automating your monthly production routine:**

```
> Plan 5 icon pack themes for this month.
  Make sure they don't overlap with the themes already in prompts/icons/.
  Pick themes that have demand on Etsy.
```

```
> Sort the new images in the images/ folder by theme
  and organize them into the organized/ folder.
  Name each theme folder in English.
```
