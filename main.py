import ssl, certifi, os
from pytubefix import YouTube
import tkinter as tk
from tkinter import filedialog

# Fix SSL issue on macOS
ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())

def download_video(url, save_path):
    try:
        yt = YouTube(url)
        streams = yt.streams.filter(progressive=True, file_extension="mp4")
        highest_resolution_stream = streams.get_highest_resolution()
        highest_resolution_stream.download(output_path=save_path)
        print("✅ Video Downloaded Successfully")
    except Exception as e:
        print("❌ Error:", e)

def open_file_dialog():
    folder = filedialog.askdirectory()
    if folder:
        print(f"Selected folder: {folder}")
        return folder

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()

    video_url = input("Enter the url of the video: ")
    save_dir = open_file_dialog()

    if save_dir:
        print("Started Downloading..")
        download_video(video_url, save_dir)
    else:
        print("Invalid save location.")
