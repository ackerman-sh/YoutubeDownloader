# 🎥 YouTube MP4 Downloader  

A lightweight Flask-based web application to download YouTube videos in **MP4 format**.  
Built with **Python**, **yt-dlp**, and a clean **Tailwind CSS** UI.  

---

## 📌 Features  
- 🎬 Download **single YouTube videos**.  
- 📥 Choose resolution (720p, 360p, etc.).  
- 🖼️ Fetch video metadata (title, thumbnail).  
- 🚦 Real-time loading indicators.  
- ⚡ Lightweight & ad-free.  

---

## 🛠️ Tech Stack  
- **Frontend:** HTML, Tailwind CSS  
- **Backend:** Flask (Python)  
- **Video Processing:** yt-dlp  

---

## 📂 Project Structure  
```bash
.
├── app.py               # Main Flask app
├── downloads/           # Downloaded videos stored here
├── templates/           # HTML templates
│   └── index.html
├── requirements.txt     # Dependencies
└── README.md
```

---

## 🚀 Installation
### 1. Clone the repo:
```bash
git clone https://github.com/ackerman-sh/YoutubePlaylistDownloader.git
cd YoutubePlaylistDownloader
```

### 2. Create and activate a virtual environment:
```bash
python -m venv env
source env/bin/activate   # Linux/Mac
env\Scripts\activate      # Windows
```

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Set up YouTube Data API Key:
#### 🔑 Getting a YouTube Data API Key
- Go to the [Google Cloud Console](https://console.cloud.google.com/).
- Sign in with your Google account.
- Create a new project (or select an existing one).
- In the left sidebar, navigate to **APIs & Services** → **Library**.
- Search for **YouTube Data API v3** and click **Enable**.
- Go to **APIs & Services** → **Credentials**.
- Click **Create Credentials** → **API Key**.
- Copy the generated API key.
- (Optional but recommended) Restrict your key:
  - Click **Edit API Key** → **Application restrictions** (HTTP referrers or IPs).
  - Under **API restrictions**, select **YouTube Data API v3**.
  - Save changes.

#### ⚙️ Setting it up in this project
- Open `app.py`.
- Find this line:
  ```python
  API_KEY = "YOUR_API_KEY_HERE"
  ```
- Replace `"YOUR_API_KEY_HERE"` with your API key.  
  Example:
  ```python
  API_KEY = "AIzaSyDk-ExampleKey123456789"
  ```
- Now the app can connect to YouTube and fetch playlist videos.

### 5. Run the app:
```bash
python app.py
```

### 6. Open in browser:
```
http://127.0.0.1:5000
```

---

## ⚖️ Disclaimer
This project is for educational and personal use only.  
Respect YouTube’s Terms of Service.
