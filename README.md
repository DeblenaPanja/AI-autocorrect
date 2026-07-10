# AI Live Auto-Correct Tool ✨

A seamless, real-time grammar and copyediting tool powered by AI. Designed to run completely in the background, this tool watches as you type and automatically restructures messy sentences, fixes spelling errors, and perfects punctuation the moment you pause—no buttons required.

Instead of relying on rigid, traditional spell-checking dictionaries, this application leverages the power of Small Language Models (SLMs) via the **NVIDIA NIM API** to understand the actual context and meaning of your text.

## 🚀 Key Features

* **Real-Time Debouncing:** The UI intelligently waits for a 1.5-second pause in typing before sending requests, ensuring a smooth, interruption-free writing experience.
* **Context-Aware Corrections:** Uses NVIDIA's `nemotron-mini-4b-instruct` model to understand the *meaning* of a sentence, not just individual words.
* **Lightweight Architecture:** Built with a Python/Flask backend, replacing heavy local machine learning libraries with a streamlined, API-driven design.
* **Secure API Management:** Utilizes `python-dotenv` to keep API keys completely secure and out of the source code.

## 🛠️ Tech Stack

* **Frontend:** Vanilla JavaScript, HTML5, CSS3 
* **Backend:** Python, Flask, Flask-CORS
* **AI Integration:** OpenAI Python SDK, NVIDIA NIM API (Nemotron-Mini-4B)

---

## 💻 Project Structure

```text
ai-grammar-corrector/
├── backend/
│   ├── app.py                 # Flask server and API logic
│   ├── requirements.txt       # Python dependencies
│   └── .env                   # (Ignored by Git) API Keys 
└── frontend/
    ├── index.html             # Main user interface
    ├── style.css              # UI styling
    └── script.js              # Debouncing logic and API fetch requests
```

⚙️ Installation & Setup
Follow these steps to run the tool locally on your machine.

1. Clone the repository
Bash
```
git clone [https://github.com/your-username/ai-grammar-corrector.git](https://github.com/your-username/ai-grammar-corrector.git)
cd ai-grammar-corrector
```

3. Set up the Backend
Navigate to the backend folder and create a virtual environment:

Bash
```
cd backend
python -m venv venv
```
Activate the virtual environment:

Windows:``` venv\Scripts\activate ```

Mac/Linux:``` source venv/bin/activate ```

Install the required dependencies:

Bash
```
pip install -r requirements.txt
```
3. Configure the Environment Variables
Create a file named .env inside the backend/ folder and add your NVIDIA API key:

Plaintext
```
NVIDIA_API_KEY=nvapi-your-api-key-here
```
(Note: You can get a free API key from the NVIDIA API Catalog.)

4. Run the Application
Start the Flask backend server:

Bash
```
python app.py
The backend will run silently on http://127.0.0.1:5000/.
```

Finally, open the frontend/index.html file directly in your web browser. Start typing in the text box, pause for a second, and watch the AI instantly correct your text!

🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute.
