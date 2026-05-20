import os
import google.generativeai as genai
from dotenv import load_dotenv

# Muat API Key dari .env
load_dotenv()
genai.configure(api_key=os.getenv("API_KEY"))

print("Mencari model yang tersedia untuk API Key ini...")
print("-" * 40)

# Cek semua model yang mendukung pembuatan teks
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)

print("-" * 40)
print("Selesai! Pilih salah satu nama model di atas.")
