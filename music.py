pip install spotipy yt-dlp

import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import yt_dlp
import urllib.parse
import tkinter as tk
from tkinter import messagebox

# Spotify API setup
client_id = '41f5ebdde57b4f45bfac4b7a8a6d7bab'
client_secret = 'fce1cad427e74600ad281a01a28c4227'

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=client_id,
    client_secret=client_secret
))

def get_song_info(song_name):
    results = sp.search(q=song_name, limit=1)
    if results['tracks']['items']:
        track = results['tracks']['items'][0]
        title = track['name']
        artist = track['artists'][0]['name']
        return f"{title} {artist}"
    else:
        return None

def download_song_from_youtube(query):
    search_query = urllib.parse.quote(query)
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{query}.%(ext)s',
        'quiet': True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([f"ytsearch:{query}"])  # Searches and downloads the first result
        return "Download complete!"
    except Exception as e:
        return f"Error: {str(e)}"

def on_download_button_click():
    song_input = song_entry.get()
    song_query = get_song_info(song_input)
    if song_query:
        result_message = download_song_from_youtube(song_query)
        messagebox.showinfo("Download Status", result_message)
    else:
        messagebox.showerror("Error", "Song not found on Spotify.")

# Create the main application window
root = tk.Tk()
root.title("Song Downloader")

# Create the label, text entry, and button for song input
label = tk.Label(root, text="Enter the song name:")
label.pack(padx=10, pady=10)

song_entry = tk.Entry(root, width=40)
song_entry.pack(padx=10, pady=10)

download_button = tk.Button(root, text="Download Song", command=on_download_button_click)
download_button.pack(padx=10, pady=20)

# Run the app
root.mainloop()

