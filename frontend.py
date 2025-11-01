from pytube import YouTube
import streamlit as stl;
#from test import vid_title;


stl.header("YOUTUBE DOWNLOADER")
stl.title("Paste the YOUTUBE link in below box")
link = stl.text_input("Enter the Link Here....")

def func(link):
    yt_tube = YouTube(link)
    title = yt_tube.title
    url = yt_tube.thumbnail_url
    return title,url




button_clicked = stl.button("Info")
if button_clicked:
    title,url = func(link)
    stl.write(title)
    stl.image(url, caption='Thumbnail Picture', use_column_width=True)
    
    
    resolutions = ["1080p", "720p", "480p", "360p", "144p"]
    selected_resolution = stl.button("Download 1080p")

    for resolution in resolutions:
        if stl.button(f"Download {resolution}"):
            selected_resolution = resolution

    # Display the selected resolution
    if selected_resolution:
        stl.write(f"Selected resolution: {selected_resolution}")

