import os
import re
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)

api_key = os.getenv("NVIDIA_API_KEY")
client = None

if not api_key:
    print("⚠️ NVIDIA_API_KEY is missing; falling back to offline correction.")
else:
    client = OpenAI(
        base_url="https://integrate.api.nvidia.com/v1",
        api_key=api_key,
    )

SYSTEM_PROMPT = """You are an expert copyeditor.
Your strict task is to correct spelling, grammar, and punctuation mistakes in the text provided.
- If the text is a single misspelled word, provide the correct spelling.
- If it is a sentence or paragraph, fix the errors while maintaining the original tone and meaning.
- ONLY output the corrected text. Do NOT add conversational filler, explanations, or quotation marks.
- If the text is already perfect, return it exactly as it is."""

COMMON_FIXES = {
    "teh": "the",
    "thier": "their",
    "seperate": "separate",
    "recieve": "receive",
    "occured": "occurred",
    "definately": "definitely",
    "begining": "beginning",
    "wierd": "weird",
    "dont": "don't",
    "cant": "can't",
    "wont": "won't",
    "im": "I'm",
    "doesnt": "doesn't",
    "isnt": "isn't",
    "arent": "aren't",
    "youre": "you're",
    "were": "we're",
}


def basic_correct_text(text: str) -> str:
    corrected = text.strip()
    corrected = re.sub(r"\s+", " ", corrected)

    for wrong, right in COMMON_FIXES.items():
        corrected = re.sub(rf"\b{re.escape(wrong)}\b", right, corrected, flags=re.IGNORECASE)

    corrected = re.sub(r"\s+([,.;:!?])", r"\1", corrected)
    corrected = re.sub(r"([!?.,;:])([A-Za-z])", r"\1 \2", corrected)

    if corrected and corrected[-1] not in ".!?":
        if len(corrected.split()) >= 6:
            corrected += "."

    return corrected


@app.route('/', methods=['GET'])
def home():
    return send_from_directory(app.static_folder, 'index.html')


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok"})


@app.route('/correct', methods=['POST'])
def correct_text():
    data = request.get_json(silent=True) or {}
    messy_text = str(data.get('text', '')).strip()

    if not messy_text:
        return jsonify({"corrected_text": ""})

    if client is None:
        return jsonify({"corrected_text": basic_correct_text(messy_text)})

    try:
        completion = client.chat.completions.create(
            model="nvidia/nemotron-mini-4b-instruct",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": messy_text},
            ],
            temperature=0.2,
            max_tokens=1024,
        )

        fixed_text = completion.choices[0].message.content.strip()
        return jsonify({"corrected_text": fixed_text or basic_correct_text(messy_text)})

    except Exception as exc:
        print(f"API Error: {exc}")
        return jsonify({"corrected_text": basic_correct_text(messy_text)})


@app.route('/<path:path>', methods=['GET'])
def serve_static(path):
    return send_from_directory(app.static_folder, path)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)