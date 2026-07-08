from flask import Flask, request, jsonify
from flask_cors import CORS
from groq import Groq
import os

app = Flask(__name__)
CORS(app) # Sitenin buna bağlanmasına izin ver

# Vercel'e ekleyeceğin anahtar buradan otomatik çekilecek
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.route('/', methods=['POST'])
def home():
    user_q = request.json.get('soru')
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": user_q}]
    )
    return jsonify({"cevap": res.choices[0].message.content})
