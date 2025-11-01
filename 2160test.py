from pytube import YouTube
from pytube import Playlist

# for 1080 resolution
import moviepy.editor as mp
import shutil


## for 2160 converter 
import ffmpeg

def video_downloader(link, place='Downloads'):
    yt_tube = YouTube(link)
    video_stream = yt_tube.streams.get_highest_resolution()
    print(f"Downloading....{yt_tube.title} || size = {video_stream.filesize_mb} MB || resolution  = {video_stream.resolution}")
    try:
        video_stream.download(f'./{place}');
    except:
        print("Error has occurred....")
    print("Downloaded Successfully!!!")
    
    
def Playlist_downloader(link):
    yTube_Playlist = Playlist(link)
    print(f'Downlaoding......{yTube_Playlist.title}')
    print(f"Downloading total no of videos: {yTube_Playlist.length}")
    for url in yTube_Playlist.video_urls:
        video_downloader(url,yTube_Playlist.title)
    print("COMPLETE PLAYLIST DOWNLOAD SUCCESSFULL!!!!")
    
    
    
    
## Downloader for 1080p video resolution with high quality audio
def video_audio_combiner(title , vid , aud , file_link):
    video_clip = mp.VideoFileClip(vid+file_link)
    audio_clip = mp.AudioFileClip(aud+file_link)
    final_clip = video_clip.set_audio(audio_clip)
    final_clip.write_videofile(title + ".mp4")
    shutil.rmtree(vid)
    shutil.rmtree(aud)


def video_converter_webm_to_mp4(input_file,output_file):
    input_stream = ffmpeg.input(input_file)
    output_stream = input_stream.output(output_file, format='mp4')
    output_stream.run()
    
def video1080_downloader(link, place='Downloads'):
    yt_tube = YouTube(link)
    video_stream = yt_tube.streams.get_by_itag("137")
    audio_stream = yt_tube.streams.get_audio_only()
    print(f"Downloading....{yt_tube.title} || size = {video_stream.filesize_mb} MB || resolution = {video_stream.resolution}")
    try:
        video_stream.download(f'./{place}/video');
        audio_stream.download(f'./{place}/audio');
        video_audio_combiner(yt_tube.title, f'./{place}/video' , f'./{place}/audio' , f'/{yt_tube.title}.mp4' )
    except:
        print("Error has occurred....")
    print("Downloaded Successfully!!!")  
    
    
def video2160_downloader(link, place='Downloads'):
    yt_tube = YouTube(link)
    video_stream = yt_tube.streams.get_by_itag("313")
    audio_stream = yt_tube.streams.get_audio_only()
    print(f"Downloading....{yt_tube.title} || size = {video_stream.filesize_mb} MB || resolution = {video_stream.resolution}")
    try:
        video_stream.download(f'./{place}/video')
        audio_stream.download(f'./{place}/audio')
        video_converter_webm_to_mp4(f'./{place}/video/{yt_tube.title}.webm',f'./{place}/video/{yt_tube.title}.mp4');
        video_audio_combiner(yt_tube.title, f'./{place}/video' , f'./{place}/audio' , f'/{yt_tube.title}.mp4' )
    except:
        print("Error has occurred....")
    print("Downloaded Successfully!!!")  


choice = input("""Press 1 : if you want to download a video 
               \nPress 2: if you want to download the entire Playlist
               \nPress 3: If you want to download a 1080p resolution video
               \nPress 4: If you want to download a 2160p resolution video
               \nEnter Here: """)
if choice == '1':
    link = input("Enter the link to the video: ")
    #video_downloader(link)
elif choice == '2':
    link = input("Enter the link for the Yotube Playlist: ")
    #Playlist_downloader(link)
elif choice == '3':
    link = input("Enter the link for the 1080p Video: ")
    #video1080_downloader(link)
elif choice == '4':
    link = input("Enter the link for the 2160p Video: ")
    video2160_downloader(link)
    
else:
    print("Wrong Option Invalid Option")