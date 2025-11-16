import cv2
from deepface import DeepFace
from utils import normalize_emotion_label, pick_song_for_mood, open_youtube_search

print(">>> Starting CLI App...")

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Could not open webcam")

frame_count = 0
last_mood = None

print("Press 'q' to quit.\n")
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.flip(frame, 1)
    frame_count += 1

    if frame_count % 10 == 0:
        try:
            res = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            mood = normalize_emotion_label(res.get("dominant_emotion", "neutral"))
        except Exception as e:
            print("DeepFace error:", e)
            mood = "neutral"

        if mood != last_mood:
            song = pick_song_for_mood(mood)
            print(f"Detected mood: {mood} -> Suggested song: {song}")
            open_youtube_search(song)
            last_mood = mood

    cv2.putText(frame, f"Mood: {last_mood or '...'}", (10,30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.imshow("Mood Detector", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
