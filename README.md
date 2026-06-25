# YouTube Downloader

A simple Python command-line application that downloads a YouTube video in the best available quality using **yt-dlp**.

## Features

* Download a single YouTube video by pasting its URL.
* Automatically downloads the best available audio.
* Quality selection:

  * Prefer **1080p**.
  * If **1080p** is unavailable but **1440p** is available, download **1440p**.
  * Otherwise download the highest available quality.
* Automatically merges video and audio into a single **MP4** file.
* Saves videos to:

```text
C:\Personal\videos
```

* Uses Windows-safe filenames.

---

## Requirements

* Python 3.11+
* uv
* FFmpeg

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd youtube-downloader
```

Install dependencies:

```bash
uv sync
```

Install FFmpeg.

### Windows

```powershell
winget install Gyan.FFmpeg
```

Verify the installation:

```bash
ffmpeg -version
```

---

## Running

Start the downloader:

```bash
uv run main.py
```

Paste the YouTube URL when prompted:

```text
Paste YouTube URL:
https://www.youtube.com/watch?v=XXXXXXXXXXX
```

The downloaded video will be saved to:

```text
C:\Personal\videos
```

---

## Quality Selection Logic

| Available Qualities    | Downloaded |
| ---------------------- | ---------- |
| 4K, 1440p, 1080p, 720p | 1080p      |
| 4K, 1440p, 720p        | 1440p      |
| 4K, 720p               | 720p       |
| 720p, 480p             | 720p       |
| 480p                   | 480p       |

---

## Project Structure

```text
youtube-downloader/
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## Dependencies

* yt-dlp
* FFmpeg

---

## License

This project is provided for educational and personal use. Please respect YouTube's Terms of Service and applicable copyright laws when downloading content.
