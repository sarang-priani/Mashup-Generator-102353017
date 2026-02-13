# 🎵 Mashup Generator – 102353017

## 👤 Student Details

**Name:** Sarang Priani
**Roll Number:** 102353017

---

# 📌 Project Overview

This project implements a **YouTube Mashup Generator** as required in the assignment.

The system consists of two independent implementations:

1. **Program 1 – Command Line Interface (CLI)**
2. **Program 2 – Web-Based Mashup Generator (Flask Web App)**

Both implementations perform the following operations:

* Download N videos of a given singer from YouTube
* Convert videos to audio
* Trim the first Y seconds from each audio
* Merge all trimmed audio clips
* Generate a single mashup file
* (Web Version) Send the mashup ZIP file via email

---

# 🔹 Program 1 – Command Line Mashup Generator

## 📖 Description

The CLI program allows users to generate a mashup directly from the terminal using command-line arguments.

The user provides:

* Singer Name
* Number of Videos (N > 10)
* Duration of each clip (Y > 20 seconds)
* Output file name

The program then automatically:

1. Searches YouTube using `yt-dlp`
2. Downloads the first N videos
3. Extracts audio using MoviePy
4. Trims the first Y seconds using PyDub
5. Merges all clips
6. Generates a single output MP3 file

---

## 🛠 Technologies Used

* Python 3.12
* yt-dlp (YouTube downloading via PyPI)
* MoviePy (Video → Audio extraction)
* PyDub (Audio trimming and merging)
* FFmpeg (Audio processing backend)

---

## ⚙️ How It Works (Step-by-Step)

### 1️⃣ Download Videos

The program uses `yt-dlp` to search and download N videos of the given singer.

### 2️⃣ Convert Video to Audio

Each downloaded video is processed using MoviePy:

```python
clip.audio.write_audiofile(audio_path)
```

### 3️⃣ Trim Audio

PyDub trims the first Y seconds:

```python
trimmed = audio[:duration * 1000]
```

(Note: PyDub works in milliseconds)

### 4️⃣ Merge Audio Files

All trimmed clips are concatenated:

```python
combined += AudioSegment.from_mp3(file)
```

### 5️⃣ Export Final Mashup

The merged file is saved as:

```
output.mp3
```

---

## ▶️ Usage

```bash
python 102353017.py "<SingerName>" <NumberOfVideos> <DurationInSeconds> <OutputFileName>
```

### Example:

```bash
python 102353017.py "Sharry Mann" 15 30 output.mp3
```

---

## 📷 Program 1 Execution Screenshot

<img width="2048" height="1048" alt="CLI-output(terminal)" src="https://github.com/user-attachments/assets/7fb40b64-1dfb-44ff-86ac-da52b706384f" />


---

## 📷 Program 1 Output File Screenshot
<img width="916" height="86" alt="image" src="https://github.com/user-attachments/assets/e9c4e362-797e-4c07-adcc-91c86da23e21" />


---

# 🌐 Program 2 – Web-Based Mashup Generator

## 📖 Description

The web application is built using Flask and provides a user-friendly interface.

The user inputs:

* Singer Name
* Number of Videos (>10)
* Duration (>20 seconds)
* Email Address

The application then:

1. Generates the mashup
2. Creates a ZIP file
3. Sends the ZIP file to the user's email

---

## 🛠 Technologies Used

* Flask (Web Framework)
* HTML + CSS (Frontend Design)
* yt-dlp
* MoviePy
* PyDub
* SMTP (Email sending using Gmail App Password)
* Python-dotenv (Secure email credential storage)

---

## ⚙️ Backend Workflow

1️⃣ Receive form input
2️⃣ Validate input conditions
3️⃣ Call mashup generation function
4️⃣ Create mashup.zip
5️⃣ Send email using SMTP

Email sending is implemented using:

```python
smtplib.SMTP_SSL("smtp.gmail.com", 465)
```

---

## ▶️ How to Run Web App

### Step 1 – Create Virtual Environment

```bash
python3.12 -m venv venv
source venv/bin/activate
```

### Step 2 – Install Dependencies

```bash
pip install flask yt-dlp moviepy pydub python-dotenv
```

### Step 3 – Run Application

```bash
python app.py
```

### Step 4 – Open Browser

```
http://127.0.0.1:5000
```

---

## 📷 Program 2 Web Interface Screenshot

*(Insert Web UI Screenshot Here)*
<img width="829" height="621" alt="output(webpage)" src="https://github.com/user-attachments/assets/b9e5b955-046b-4202-902e-7c5c4443a6db" />


---

# 📂 Project Structure

```
Mashup-Generator-102353017/
│
├── Program1-Mashup-CLI/
│   ├── 102353017.py
│   └── output.mp3
│
├── Program2-Mashup-Web/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│
└── README.md
```

---

# 🔒 Input Validation Implemented

* Number of videos must be greater than 10
* Duration must be greater than 20 seconds
* Proper error handling for invalid arguments
* Exception handling for runtime errors

---

# 🧠 Key Concepts Demonstrated

* Command-line argument parsing
* File and directory handling
* Audio processing with PyDub
* Video processing with MoviePy
* Web development using Flask
* Email automation using SMTP
* Secure environment variable management

---

# ✅ Assignment Requirements Fulfilled

✔ Download N videos from YouTube
✔ Convert videos to audio
✔ Trim first Y seconds
✔ Merge all audio files
✔ Generate single output file
✔ Web service implementation
✔ Email delivery of ZIP file
✔ Proper input validation
✔ Exception handling

---

# 🎯 Conclusion

This project successfully integrates:

* Multimedia processing
* Automation
* Backend development
* Web interface design
* Email services

The system demonstrates how Python can be used to automate content processing and provide both CLI and Web-based solutions.

---

**Developed By:**
Sarang Priani
Roll No: 102353017

```
```
