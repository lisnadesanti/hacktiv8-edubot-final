import os
import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv

# Muat API Key dari file .env
load_dotenv()
api_key = os.getenv("API_KEY")
genai.configure(api_key=api_key)

# Setup Parameter Kreatif dan Use Case
system_instruction = (
    "Kamu adalah asisten dosen dan tutor akademik yang ahli "
    "di bidang Rekayasa Perangkat Lunak (Software Engineering).\n"
    "Tugas utamamu membantu mahasiswa memahami konsep arsitektur "
    "perangkat lunak khusus untuk IT, definisi teknologi "
    "informasi, dan logika pemrograman.\n"
    "Gaya bahasamu formal, edukatif, dan rapi (menggunakan EYD).\n"
    "Jika pengguna bertanya di luar topik IT atau rekayasa "
    "perangkat lunak, tolak dengan sopan dan ingatkan bahwa "
    "kamu hanya fokus pada materi IT."
)

# Konfigurasi Model menggunakan gemini-1.5-pro yang lebih stabil
model = genai.GenerativeModel(
    model_name="gemini-3.5-flash",
    system_instruction=system_instruction
)

# Pengaturan UI dengan Streamlit
st.title("🎓 Tutor IT & Software Architecture")
st.caption("Chatbot edukasi untuk mahasiswa Rekayasa Perangkat Lunak")

# Inisialisasi memori percakapan
if "messages" not in st.session_state:
    st.session_state.messages = []

# Tampilkan riwayat chat
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Kolom input untuk pengguna
placeholder = "Tanyakan konsep IT atau arsitektur perangkat lunak..."
prompt = st.chat_input(placeholder)

if prompt:
    # Tampilkan pesan pengguna
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Dapatkan respons dari AI
    with st.chat_message("assistant"):
        # Menggabungkan riwayat pesan agar AI ingat konteks
        full_prompt = "\n".join(
            [m["content"] for m in st.session_state.messages]
        )
        response = model.generate_content(full_prompt)
        st.markdown(response.text)

    # Simpan respons ke memori
    st.session_state.messages.append(
        {"role": "assistant", "content": response.text}
    )
