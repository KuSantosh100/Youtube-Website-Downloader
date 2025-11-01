from pytube import YouTube
from pytube import Playlist

yt_tube = YouTube('https://www.youtube.com/watch?v=GsFLMQ1u9QQ')

print(yt_tube.title)
#print(yt_tube.thumbnail_url)

#for _ in yt_tube.streams:
#    print(_.resolution)
#
#print(yt_tube.check_availability())
#for _ in yt_tube.streams:
#    print(_)
#    print(_.itag)
#    print(type(_.itag))
#    print(_.resolution)
#    print(_.filesize_mb)
#yt_tube.streams.filter(progressive=True)


#ll = yt_tube.streams.filter(progressive=True)
#stream = yt_tube.streams.get_by_resolution("720p")
#print(stream)
#stream.download()


#from pytube import YouTube

#yt_tube = YouTube('https://www.youtube.com/watch?v=gJLVTKhTnog')

#print(yt_tube.title)
#print(yt_tube.thumbnail_url)
#print(yt_tube.streams.filter(progressive=True))
#print(yt_tube.streams)


#ll = yt_tube.streams.filter(progressive=True)
#stream = yt_tube.streams.get_by_resolution("720p")
#print(stream)
#stream.download()



yTube_Playlist = Playlist('https://www.youtube.com/playlist?list=PLTuLT41GAz8FD-BtcrJQGeJ16jYGqByA1')
print(f'Downlaoding......{yTube_Playlist.title}')
print(f"Downloading total no of videos: {yTube_Playlist.length}")
#option_itag = video_options(yTube_Playlist.video_urls[0])
print(yTube_Playlist.video_urls[0])
print(yTube_Playlist.url_generator)