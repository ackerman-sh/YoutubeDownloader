from flask import Flask, request, render_template, send_file, jsonify
from googleapiclient.discovery import build
from urllib.parse import urlparse, parse_qs
import yt_dlp
import os
import zipfile
import shutil

app = Flask(__name__)

API_KEY = "YOUR_API_KEY_HERE" 

def get_playlist_videos(playlist_id):
    youtube = build('youtube', 'v3', developerKey=API_KEY)
    videos = []
    next_page_token = None
    while True:
        pl_request = youtube.playlistItems().list(
            part='contentDetails,snippet',
            playlistId=playlist_id,
            maxResults=50,
            pageToken=next_page_token
        )
        pl_response = pl_request.execute()
        videos.extend([{
            'id': item['contentDetails']['videoId'],
            'title': item['snippet']['title'],
            'thumbnail': item['snippet']['thumbnails']['default']['url']
        } for item in pl_response['items']])
        next_page_token = pl_response.get('nextPageToken')
        if not next_page_token:
            break
    return videos

def get_video_info(video_id):
    youtube = build('youtube', 'v3', developerKey=API_KEY)
    video_response = youtube.videos().list(part='snippet', id=video_id).execute()
    title = video_response['items'][0]['snippet']['title']
    thumbnail = video_response['items'][0]['snippet']['thumbnails']['default']['url']
    return {'title': title, 'thumbnail': thumbnail}

def download_video(url, resolution, output_path='downloads'):
    ydl_opts = {
        'format': resolution,
        'outtmpl': f'{output_path}/%(title)s.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        info = ydl.extract_info(url, download=False)
        filename = ydl.prepare_filename(info)
    return filename

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/fetch_video_info', methods=['POST'])
def fetch_video_info():
    url = request.form['url']
    parsed_url = urlparse(url)
    query_params = parse_qs(parsed_url.query)
    video_id = query_params.get('v', [None])[0]
    if not video_id:
        return jsonify({'error': 'Invalid video URL'})
    info = get_video_info(video_id)
    return jsonify(info)

@app.route('/fetch_playlist_info', methods=['POST'])
def fetch_playlist_info():
    url = request.form['url']
    parsed_url = urlparse(url)
    query_params = parse_qs(parsed_url.query)
    playlist_id = query_params.get('list', [None])[0]
    if not playlist_id:
        return jsonify({'error': 'Invalid playlist URL'})
    videos = get_playlist_videos(playlist_id)
    return jsonify({'videos': videos})

@app.route('/download_video', methods=['POST'])
def download_video_route():
    url = request.form['url']
    resolution = request.form['resolution']
    try:
        file_path = download_video(url, resolution)
        youtube = build('youtube', 'v3', developerKey=API_KEY)
        video_id = parse_qs(urlparse(url).query).get('v', [None])[0]
        video_response = youtube.videos().list(part='snippet', id=video_id).execute()
        title = video_response['items'][0]['snippet']['title']
        clean_title = "".join(c for c in title if c.isalnum() or c in (' ', '-', '_')).rstrip()
        new_file_path = f"downloads/{clean_title}.mp4"
        os.rename(file_path, new_file_path)
        return send_file(new_file_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)})

@app.route('/download_playlist', methods=['POST'])
def download_playlist_route():
    url = request.form['url']
    resolution = request.form['resolution']
    video_ids = request.form['videoIds'].split(',')
    try:
        playlist_id = parse_qs(urlparse(url).query).get('list', [None])[0]
        playlist_dir = f"downloads/playlist_{playlist_id}"
        os.makedirs(playlist_dir, exist_ok=True)

        for vid in video_ids:
            try:
                video_url = f"https://www.youtube.com/watch?v={vid}"
                download_video(video_url, resolution, output_path=playlist_dir)
            except Exception as e:
                print(f"Failed to download video {vid}: {e}")
                continue

        zip_path = f"downloads/playlist_{playlist_id}.zip"
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, _, files in os.walk(playlist_dir):
                for file in files:
                    zipf.write(os.path.join(root, file), file)

        shutil.rmtree(playlist_dir)
        return send_file(zip_path, as_attachment=True)
    except Exception as e:
        return jsonify({'error': str(e)})

if __name__ == '__main__':
    os.makedirs('downloads', exist_ok=True)
    app.run(debug=True)