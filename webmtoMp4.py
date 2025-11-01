from pytube import YouTube
from pytube import Playlist

# for 1080 resolution
import moviepy.editor as mp
import shutil


## for 2160 converter 
import ffmpeg

link = "https://www.youtube.com/watch?v=GsFLMQ1u9QQ"
place = "testingDownloads"
yt_tube = YouTube(link)
#video_stream = yt_tube.streams.get_by_itag("313")
#audio_stream = yt_tube.streams.get_audio_only()
#print(f"Downloading....{yt_tube.title} || size = {video_stream.filesize_mb} MB || resolution = {video_stream.resolution}")
#video_stream.download(f'./{place}/video')
#audio_stream.download(f'./{place}/audio')



import os
import subprocess

def convert_webm_to_mp4(input_file):
    # Extracting the file name and extension from the input file path
    file_name, file_extension = os.path.splitext(os.path.basename(input_file))

    # Constructing the output file path with the same name but with .mp4 extension
    output_file = f"{file_name}.mp4"

    try:
        subprocess.run(['ffmpeg', '-i', input_file, output_file])
        print(f"Conversion completed: {output_file}")
    except Exception as e:
        print(f"Error during conversion: {e}")

# Example usage:
input_webm_file = r"C:\Users\ASUS\Desktop\Ytube_download\testingDownloads\video\Dil Haareya.webm"

convert_webm_to_mp4(input_webm_file)
