import pandas, seaborn, matplotlib, spotipy



import spotipy
from spotipy.oauth2 import SpotifyOAuth
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- AUTHENTICATION ---
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="3b1122bc03c04e3d81781a1ccba62a26",
    client_secret="5713594710f54f70b13b39d6ba2d0495",
    redirect_uri="http://127.0.0.1:8000/callback",
    scope="user-top-read user-read-recently-played"
))

# --- FETCH TOP ARTISTS ---
top_artists = sp.current_user_top_artists(limit=10, time_range='long_term')
artist_names = [a['name'] for a in top_artists['items']]
artist_popularity = [a['popularity'] for a in top_artists['items']]

# --- FETCH TOP TRACKS ---
top_tracks = sp.current_user_top_tracks(limit=10, time_range='long_term')
track_names = [t['name'] for t in top_tracks['items']]
track_popularity = [t['popularity'] for t in top_tracks['items']]
track_artists = [t['artists'][0]['name'] for t in top_tracks['items']]

# --- GENRES ---
genres = []
for artist in top_artists['items']:
    genres.extend(artist['genres'])
genre_counts = pd.Series(genres).value_counts().head(10)

# --- RECENTLY PLAYED TIME ---
recent = sp.current_user_recently_played(limit=50)
total_ms = sum([item['track']['duration_ms'] for item in recent['items']])
total_min = total_ms / (1000 * 60)

print("\n🎤 Top Artists:")
print(pd.Series(artist_names))

print("\n🎵 Top Songs:")
print(pd.DataFrame({'Track': track_names, 'Artist': track_artists}))

print("\n🎧 Top Genres:")
print(genre_counts)

print(f"\n🕒 Estimated Listening Time (last 50 tracks): {total_min:.1f} minutes")

# --- VISUALIZATIONS ---

sns.set(style="whitegrid", palette="muted")

# 1️⃣ Top Artists Popularity
plt.figure(figsize=(10,5))
sns.barplot(x=artist_popularity, y=artist_names)
plt.title("Top 10 Artists by Popularity")
plt.xlabel("Popularity")
plt.ylabel("Artist")
plt.tight_layout()
plt.show()

# 2️⃣ Top Tracks Popularity
plt.figure(figsize=(10,5))
sns.barplot(x=track_popularity, y=track_names)
plt.title("Top 10 Tracks by Popularity")
plt.xlabel("Popularity")
plt.ylabel("Track")
plt.tight_layout()
plt.show()

# 3️⃣ Top Genres
plt.figure(figsize=(8,5))
sns.barplot(x=genre_counts.values, y=genre_counts.index)
plt.title("Top 10 Genres")
plt.xlabel("Count")
plt.ylabel("Genre")
plt.tight_layout()
plt.show()

# 4️⃣ Listening Time Pie Chart (optional aesthetic)
plt.figure(figsize=(4,4))
plt.pie([total_min, 1440-total_min], labels=['Listening Time', 'Other Time'],
        autopct='%1.1f%%', colors=['#1DB954', '#cccccc'])
plt.title("Your Spotify Listening Time (Recent 50 Tracks)")
plt.show()
