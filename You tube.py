# task2_youtube_downloader.py
from yt_dlp import YoutubeDL

url = input("YouTube Video URL ivvu: ")

options = {
    'format': 'best',
    'outtmpl': '%(title)s.%(ext)s',
}

with YoutubeDL(options) as ydl:
    ydl.download([url])

print("Download Complete!")
