from flask import Flask, render_template, request
import os
import yt_dlp
from moviepy import VideoFileClip
from pydub import AudioSegment
import zipfile
import smtplib
from email.message import EmailMessage
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

EMAIL_USER = os.getenv("EMAIL_USER")
EMAIL_PASS = os.getenv("EMAIL_PASS")

def create_mashup(singer, num_videos, duration):
    os.makedirs("videos", exist_ok=True)
    os.makedirs("audios", exist_ok=True)

    ydl_opts = {
        'format': 'mp4',
        'outtmpl': 'videos/%(title)s.%(ext)s',
        'quiet': True,
        'no_warnings': True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([f"ytsearch{num_videos}:{singer} songs"])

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

    combined = AudioSegment.empty()
    for file in trimmed_files:
        combined += AudioSegment.from_mp3(file)

    output_file = "mashup.mp3"
    combined.export(output_file, format="mp3")

    zip_name = "mashup.zip"
    with zipfile.ZipFile(zip_name, 'w') as zipf:
        zipf.write(output_file)

    return zip_name

def send_email(receiver_email, file_path):
    msg = EmailMessage()
    msg["Subject"] = "Your Mashup is Ready 🎵"
    msg["From"] = EMAIL_USER
    msg["To"] = receiver_email
    msg.set_content("Attached is your mashup file.")

    with open(file_path, "rb") as f:
        file_data = f.read()
        msg.add_attachment(file_data,
                           maintype="application",
                           subtype="zip",
                           filename="mashup.zip")

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_USER, EMAIL_PASS)
        smtp.send_message(msg)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        singer = request.form["singer"]
        videos = int(request.form["videos"])
        duration = int(request.form["duration"])
        email = request.form["email"]

        if videos <= 10 or duration <= 20:
            return "Videos must be >10 and Duration >20 seconds"

        zip_file = create_mashup(singer, videos, duration)
        send_email(email, zip_file)

        return "Mashup sent successfully to your email!"

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)

