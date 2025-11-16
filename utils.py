import random
import webbrowser
import urllib.parse

MOOD_TO_SONGS = {
    "happy": [
        "Pharrell Williams - Happy",
        "Justin Timberlake - Can't Stop the Feeling!",
        "Katrina & The Waves - Walking on Sunshine",
        "Bruno Mars - Uptown Funk"
    ],
    "sad": [
        "Adele - Someone Like You",
        "Coldplay - Fix You",
        "Sam Smith - Stay With Me",
        "The Fray - How to Save a Life"
    ],
    "angry": [
        "Linkin Park - In the End",
        "Nirvana - Smells Like Teen Spirit",
        "Rage Against The Machine - Killing in the Name"
    ],
    "surprise": [
        "American Authors - Best Day of My Life",
        "MGMT - Kids"
    ],
    "neutral": [
        "Lo-fi Beats",
        "Chillhop Essentials",
        "Bon Iver - Holocene"
    ],
    "fear": [
        "Billie Eilish - Bury A Friend",
        "Portishead - Roads"
    ],
    "disgust": [
        "Tool - Schism"
    ]
}

def normalize_emotion_label(label: str) -> str:
    label = label.lower()
    if label in MOOD_TO_SONGS:
        return label
    if "neutral" in label:
        return "neutral"
    if "surprise" in label or "surprised" in label:
        return "surprise"
    if "fear" in label:
        return "fear"
    if "angry" in label or "anger" in label:
        return "angry"
    return "neutral"

def pick_song_for_mood(mood: str):
    mood = normalize_emotion_label(mood)
    options = MOOD_TO_SONGS.get(mood, MOOD_TO_SONGS["neutral"])
    return random.choice(options)

def open_youtube_search(query: str):
    q = urllib.parse.quote_plus(query)
    url = f"https://www.youtube.com/results?search_query={q}"
    webbrowser.open(url)
