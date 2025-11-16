# streamlit_app.py
import streamlit_app as st
import cv2
from deepface import DeepFace
import numpy as np
import time
from utils import normalize_emotion_label, pick_song_for_mood, open_youtube_search

st.set_page_config(page_title="Mood Music Recommender", layout="wide")
st.title("🎧 Mood-Based Music Recommender (Real-time)")

col1, col2 = st.columns([2, 1])
frame_placeholder = col1.empty()
info = col2.empty()

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    st.error("Could not open webcam.")
    st.stop()

if "last_mood" not in st.session_state:
    st.session_state.last_mood = "neutral"
if "last_song" not in st.session_state:
    st.session_state.last_song = None
if "frame_count" not in st.session_state:
    st.session_state.frame_count = 0

st.sidebar.header("Settings")
analysis_interval = st.sidebar.slider("Frames between emotion analysis", 1, 50, 10)

run_button = st.sidebar.button("Start")
stop_button = st.sidebar.button("Stop")

if stop_button:
    st.session_state.running = False
if run_button:
    st.session_state.running = True

if "running" not in st.session_state:
    st.session_state.running = False

while st.session_state.running:
    ret, frame = cap.read()
    if not ret:
        st.error("Failed to read webcam feed.")
        break

    frame = cv2.flip(frame, 1)
    display = frame.copy()
    st.session_state.frame_count += 1

    if st.session_state.frame_count % analysis_interval == 0:
        try:
            result = DeepFace.analyze(display, actions=['emotion'], enforce_detection=False)
            emotion = normalize_emotion_label(result.get('dominant_emotion', 'neutral'))
        except Exception:
            emotion = "neutral"

        st.session_state.last_mood = emotion
        st.session_state.last_song = pick_song_for_mood(emotion)

    cv2.putText(display, f"Mood: {st.session_state.last_mood}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    if st.session_state.last_song:
        cv2.putText(display, f"Song: {st.session_state.last_song}", (10, 70),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,255), 1)

    display_rgb = cv2.cvtColor(display, cv2.COLOR_BGR2RGB)
    frame_placeholder.image(display_rgb, channels="RGB", use_column_width=True)

    info.markdown(f"### Current mood: **{st.session_state.last_mood}**")
    info.markdown(f"**Suggested song:** {st.session_state.last_song or '...'}")

    if st.button("🎵 Play Suggested Song"):
        open_youtube_search(st.session_state.last_song)

    time.sleep(0.05)
