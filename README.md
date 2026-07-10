# AI Grammar Corrector 📝✨

An intelligent, full-stack web application designed to act as a professional copyeditor. Instead of relying on rigid, traditional spell-checking dictionaries, this application leverages the power of Small Language Models (SLMs) via the NVIDIA NIM API to understand context, restructure messy paragraphs, and instantly fix grammar, spelling, and punctuation errors.

## 🚀 Key Features

* **Context-Aware Corrections:** Uses NVIDIA's `nemotron-mini-4b-instruct` model to understand the *meaning* of a sentence, not just individual words.
* **Lightweight Architecture:** Built with a Python/Flask backend, replacing heavy local machine learning libraries with a streamlined, API-driven design.
* **Intuitive UI:** A clean, responsive frontend built with vanilla HTML, CSS, and JavaScript for seamless user interaction.

## 🛠️ Tech Stack

* **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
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
    └── script.js              # Handles API requests to the backend

```

## ⚙️ Installation & Setup
Follow these steps to run the project locally on your machine.

1. Clone the repository
Bash
```code
git clone [https://github.com/your-username/ai-grammar-corrector.git](https://github.com/your-username/ai-grammar-corrector.git)
cd ai-grammar-corrector
```
3. Set up the Backend
Navigate to the backend folder and create a virtual environment:

Bash
```code
cd backend
python -m venv venv
```
Activate the virtual environment:

Windows:``` venv\Scripts\activate```

Mac/Linux: ```source venv/bin/activate ```

Install the required dependencies:

Bash
```code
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
The backend will run on http://127.0.0.1:5000/.
```

Finally, open the frontend/index.html file directly in your web browser to use the application! Type in any messy text and click Correct Text to see the AI in action.

🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to check the issues page if you want to contribute.
