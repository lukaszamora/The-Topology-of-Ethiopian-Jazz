import os
import time
import csv
import requests
from mutagen.easyid3 import EasyID3

# Constants
MP3_FOLDER = "/Users/lukas/Data Analysis/Topology-of-Ethio-Jazz/music-snippets"
OUTPUT_CSV = "audio_features.csv"
FAILED_LOG = "failed_files.txt"
RECCOBEATS_URL = "https://api.reccobeats.com/v1/analysis/audio-features"
DELAY_SECONDS = 1.5  # Sleep between API calls

# Define the CSV header based on the audio features we expect
CSV_HEADER = [
    "title", "artist",
    "acousticness", "danceability", "energy", "instrumentalness",
    "liveness", "loudness", "speechiness", "tempo", "valence"
]

def extract_metadata(mp3_path):
    """Extract title and artist from MP3 metadata."""
    try:
        audio = EasyID3(mp3_path)
        title = audio.get("title", ["Unknown Title"])[0]
        artist = audio.get("artist", ["Unknown Artist"])[0]
        return title, artist
    except Exception as e:
        print(f"Metadata extraction failed for {mp3_path}: {e}")
        return "Unknown Title", "Unknown Artist"

def get_audio_features(mp3_path):
    """Send MP3 to ReccoBeats API and return numerical audio features."""
    with open(mp3_path, "rb") as f:
        files = {"audioFile": (os.path.basename(mp3_path), f, "audio/mpeg")}
        response = requests.post(RECCOBEATS_URL, files=files, timeout=120)

    if response.status_code == 200:
        try:
            data = response.json()
            return {
                "acousticness": data.get("acousticness"),
                "danceability": data.get("danceability"),
                "energy": data.get("energy"),
                "instrumentalness": data.get("instrumentalness"),
                "liveness": data.get("liveness"),
                "loudness": data.get("loudness"),
                "speechiness": data.get("speechiness"),
                "tempo": data.get("tempo"),
                "valence": data.get("valence"),
            }
        except Exception as e:
            print(f"Error parsing JSON for {mp3_path}: {e}")
            return None
    else:
        print(f"API call failed ({response.status_code}) for {mp3_path}")
        print(f"Response: {response.text}")
        return None

def main():
    failed_files = []

    # Create CSV with header
    with open(OUTPUT_CSV, mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(CSV_HEADER)

        # Traverse MP3 folder
        for root, _, files in os.walk(MP3_FOLDER):
            for file in files:
                if file.lower().endswith(".mp3"):
                    mp3_path = os.path.join(root, file)

                    print(f"Processing: {mp3_path}")
                    title, artist = extract_metadata(mp3_path)
                    features = get_audio_features(mp3_path)

                    if features:
                        writer.writerow([
                            title, artist,
                            features["acousticness"], features["danceability"], features["energy"],
                            features["instrumentalness"], features["liveness"], features["loudness"],
                            features["speechiness"], features["tempo"], features["valence"]
                        ])
                    else:
                        failed_files.append(mp3_path)

                    time.sleep(DELAY_SECONDS)  # prevent API overload

    # Save failed files
    if failed_files:
        with open(FAILED_LOG, "w", encoding="utf-8") as f:
            for filepath in failed_files:
                f.write(filepath + "\n")

    print("Processing complete.")
    if failed_files:
        print(f"Some files failed. See {FAILED_LOG}")

if __name__ == "__main__":
    main()
