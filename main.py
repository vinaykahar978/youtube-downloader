from pathlib import Path

from yt_dlp import YoutubeDL

DOWNLOAD_DIR = Path(r"C:\Personal\videos")


def main():
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    url = input("Paste YouTube URL: ").strip()

    ydl_opts = {
        # Prefer 1080p.
        # If 1080p doesn't exist, allow 1440p.
        # Otherwise download the best available quality.
        "format": (
            "bestvideo[height=1080]+bestaudio/"
            "bestvideo[height=1440]+bestaudio/"
            "bestvideo+bestaudio/"
            "best"
        ),

        "merge_output_format": "mp4",

        "outtmpl": str(DOWNLOAD_DIR / "%(title)s.%(ext)s"),

        "noplaylist": True,

        # Windows-friendly filenames
        "windowsfilenames": True,
        "restrictfilenames": False,

        # Cleaner output
        "quiet": False,
        "no_warnings": True,
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


if __name__ == "__main__":
    main()