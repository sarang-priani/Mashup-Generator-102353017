import sys
import os
import yt_dlp
from moviepy import VideoFileClip
from pydub import AudioSegment

def download_videos(singer, num_videos):
    os.makedirs("videos", exist_ok=True)

    ydl_opts = {
        'format': 'mp4',
        'outtmpl': 'videos/%(title)s.%(ext)s',
        'quiet': True,'no_warnings':True,'noprogress':True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch{num_videos}:{singer} songs"])

def convert_and_trim(duration):
    os.makedirs("audios", exist_ok=True)
    trimmed_files = []

    for file in os.listdir("videos"):
        video_path = os.path.join("videos", file)

        clip = VideoFileClip(video_path)
        audio_path = f"audios/{file}.mp3"

        clip.audio.write_audiofile(audio_path)
        clip.close()

        audio = AudioSegment.from_mp3(audio_path)
        trimmed = audio[:duration * 1000]

        trimmed_path = f"audios/trimmed_{file}.mp3"
        trimmed.export(trimmed_path, format="mp3")

        trimmed_files.append(trimmed_path)

    return trimmed_files

def merge_audio(files, output):
    combined = AudioSegment.empty()

    for file in files:
        combined += AudioSegment.from_mp3(file)

    combined.export(output, format="mp3")

def main():
    if len(sys.argv) != 5:
        print("Usage: python <file>.py <SingerName> <NumberOfVideos> <Duration> <OutputFile>")
        sys.exit(1)

    singer = sys.argv[1]
    num_videos = int(sys.argv[2])
    duration = int(sys.argv[3])
    output = sys.argv[4]

    if num_videos <= 10:
        print("Number of videos must be greater than 10")
        sys.exit(1)

    if duration <= 20:
        print("Duration must be greater than 20 seconds")
        sys.exit(1)

    try:
        download_videos(singer, num_videos)
        files = convert_and_trim(duration)
        merge_audio(files, output)
        print("Mashup created successfully:", output)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()

