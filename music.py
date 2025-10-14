import os
import random
import json
import requests
import streamlit as st

# -------------------- CONFIGURE GEMINI API --------------------
API_KEY = "AIzaSyAIMIBkUcbmcUDi0I4yH3nOOxhxsxFPnfM"  # 🔹 Replace with your Gemini API key
MODEL = "gemini-1.5-flash"  # You can change model if needed
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}"

# -------------------- Static Song Data (Fallback) --------------------
songs = {
    "Happy": [
        ("Good Vibes", "Chris Janson", "https://www.youtube.com/watch?v=eXWg6r9j3fY"),
        ("Walking on Sunshine", "Katrina & The Waves", "https://www.youtube.com/watch?v=iPUmE-tne5U"),
        ("Best Day Of My Life", "American Authors", "https://www.youtube.com/watch?v=Y66j_BUCBMY")
    ],
    "Sad": [
        ("Skinny Love", "Bon Iver", "https://www.youtube.com/watch?v=ssdgFoHLwnk"),
        ("Everybody Hurts", "R.E.M.", "https://www.youtube.com/watch?v=ijZRCIrTgQc"),
        ("Happier", "Ed Sheeran", "https://www.youtube.com/watch?v=iWZmdoY1aTE")
    ],
    "Relaxed": [
        ("Weightless", "Marconi Union", "https://www.youtube.com/watch?v=UfcAVejslrU"),
        ("Banana Pancakes", "Jack Johnson", "https://www.youtube.com/watch?v=Etu6XnTSQGA"),
        ("Better Together", "Jack Johnson", "https://www.youtube.com/watch?v=u57d4_b_YgI")
    ],
    "Energetic": [
        ("Can't Stop", "Red Hot Chili Peppers", "https://www.youtube.com/watch?v=8DyziWtkfBw"),
        ("Eye of the Tiger", "Survivor", "https://www.youtube.com/watch?v=btPJPFnesV4"),
        ("Don't Stop Me Now", "Queen", "https://www.youtube.com/watch?v=HgzGwKwLmgM")
    ]
}

# -------------------- Streamlit UI --------------------
st.set_page_config(page_title="Moodify - Music Recommender", page_icon="🎶", layout="centered")

# 🎨 CSS Styling
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800&family=Roboto:wght@400;700&display=swap');
.stApp {
  background: linear-gradient(-45deg, #ff9a9e, #fad0c4, #a1c4fd, #c2e9fb);
  background-size: 400% 400%;
  animation: gradientBG 15s ease infinite;
  font-family: 'Roboto', sans-serif;
  color: #fff;
  padding-top: 50px;
}
@keyframes gradientBG {
  0%{background-position:0% 50%;}
  50%{background-position:100% 50%;}
  100%{background-position:0% 50%;}
}
h1 {
  font-family: 'Montserrat', sans-serif;
  font-size: 52px;
  font-weight: 800;
  text-align: center;
  color: #fff;
  text-shadow: 2px 2px 10px rgba(0,0,0,0.5);
  margin-bottom: 10px;
}
p.subtitle {
  font-size: 22px;
  text-align: center;
  color: #f0f0f0;
  margin-bottom: 40px;
}
.stButton>button {
  background: linear-gradient(45deg,#43cea2,#185a9d);
  color:white;
  font-size:20px;
  font-weight:bold;
  border-radius:30px;
  padding:15px 35px;
  transition: all 0.3s ease;
  box-shadow: 0 0 25px rgba(24,90,157,0.7);
}
.stButton>button:hover {
  transform: scale(1.1);
  box-shadow: 0 0 40px rgba(24,90,157,1);
}
.card {
  background: rgba(255,255,255,0.1);
  border-radius:25px;
  padding:30px;
  margin-top:25px;
  text-align:center;
  box-shadow: 0 12px 32px rgba(31,38,135,0.37);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.card:hover {
  transform: scale(1.05);
  box-shadow: 0 12px 40px rgba(31,38,135,0.6);
}
.card a {
  display:inline-block;
  margin-top:15px;
  padding:12px 28px;
  border-radius:20px;
  text-decoration:none;
  font-weight:bold;
  color:#43cea2;
  background:white;
  font-family: 'Montserrat', sans-serif;
  transition: all 0.3s ease;
}
.card a:hover {
  background:#43cea2;
  color:white;
}
</style>
""", unsafe_allow_html=True)

# -------------------- Title and Subtitle --------------------
st.markdown("<h1>🎵 Moodify</h1>", unsafe_allow_html=True)
st.markdown('<p class="subtitle">Pick your mood and get a perfect AI-powered song recommendation!</p>', unsafe_allow_html=True)

# -------------------- Mood Selection --------------------
mood_choice = st.selectbox("Select your mood:", list(songs.keys()))

# -------------------- Gemini Song Suggestion --------------------
def get_song_from_gemini(mood):
    prompt = f"Suggest one song for a {mood} mood. Respond in JSON with fields: title, artist, youtube_link."
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        response = requests.post(API_URL, headers={"Content-Type": "application/json"}, json=payload)
        data = response.json()
        result_text = data["candidates"][0]["content"]["parts"][0]["text"]
        result_json = json.loads(result_text)
        return result_json
    except Exception as e:
        return None

# -------------------- Recommend Button --------------------
if st.button("Recommend Song"):
    st.markdown("### 🔍 Finding your perfect vibe...")

    ai_song = get_song_from_gemini(mood_choice)
    if ai_song:
        st.markdown(f"""
        <div class="card">
            <h2 style="font-size:32px;">🎧 {ai_song['title']}</h2>
            <h4 style="font-size:20px;">by {ai_song['artist']}</h4>
            <a href="{ai_song['youtube_link']}" target="_blank">▶ Watch on YouTube</a>
        </div>
        """, unsafe_allow_html=True)
    else:
        # fallback if API fails
        song = random.choice(songs[mood_choice])
        st.markdown(f"""
        <div class="card">
            <h2 style="font-size:32px;">🎧 {song[0]}</h2>
            <h4 style="font-size:20px;">by {song[1]}</h4>
            <a href="{song[2]}" target="_blank">▶ Watch on YouTube</a>
        </div>
        """, unsafe_allow_html=True)