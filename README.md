# MKV to MP4 Converter

Simple GUI tool for converting `.mkv` files to `.mp4` using FFmpeg.
블랜더는 왜 영상 출력이 mkv파일이냐? 개불편하네! 걍 이걸로 변환하자 걍 내가쓸려고만들었었다 코딩할줄모른다 지피티가짜줫다 ㅅㄱ

Built with:
- Python
- PyQt6
- FFmpeg

---

## Features

- Simple drag-free GUI
- Fast conversion
- No re-encoding
- Keeps original video/audio quality
- One-click conversion

---

## Preview

![preview](screenshots/image1.png)
![preview](screenshots/image2.png)

---

## Installation

### 1. Clone repository

```bash
git clone https://github.com/YOUR_ID/mkv-to-mp4-converter.git
cd mkv-to-mp4-converter
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install FFmpeg

Download FFmpeg:

https://ffmpeg.org/download.html

Make sure FFmpeg is added to PATH.

---

## Run

```bash
python main.py
```

---

## Build EXE

```bash
pyinstaller --onefile --windowed main.py
```

---

## Tech Stack

- Python
- PyQt6
- ffmpeg-python

---

## License

MIT License

난 디자인잘하니까 gui도 쌈뽕하게 수정해올테니 기다려라