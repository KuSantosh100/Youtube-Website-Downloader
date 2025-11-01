from moviepy.editor import VideoFileClip, AudioFileClip

def merge_video_audio(video_path, audio_path, output_path):
    try:
        # Load video and audio files
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path)

        # Set the audio to the video
        video_with_audio = video.set_audio(audio)

        # Write the output to a file
        video_with_audio.write_videofile(output_path, codec="libx264", audio_codec="aac")

        print(f"Video and audio merged successfully. Saved to {output_path}")

    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
video_file = "input_video.mp4"
audio_file = "input_audio.mp3"
output_file = "output_video_with_audio.mp4"

merge_video_audio(video_file, audio_file, output_file)