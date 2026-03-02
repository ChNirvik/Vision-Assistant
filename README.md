# SpeedSolver — Vision Assistant

An AI-powered screen analysis tool that captures your screen and uses the **Groq LLaMA 3.2 Vision** model to instantly answer questions, solve problems, extract text, and more.

---

## Features

| Mode | Description |
|---|---|
| **Tutor** | Explains a problem step-by-step without giving the answer |
| **Summarize** | Extracts the main ideas from visible text |
| **Extract Text** | Transcribes all visible text on screen |
| **Direct Solve** | Returns only the correct answer (letter or number) |

---

## Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd SpeedSolver
```

### 2. Create & activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your Groq API key
Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
```
> Get a free API key at [console.groq.com](https://console.groq.com)

---

## Usage

```bash
python solver.py
```

A floating, always-on-top window will appear. Use the controls:

- **SPACE** — Capture and analyze the current screen
- **Mode button** — Cycle through Tutor / Summarize / Extract Text / Direct Solve
- **Opacity button** — Toggle window transparency (90% → 70% → 40%)
- **X button** — Close the app

---

## Requirements

- Python 3.8+
- A [Groq API key](https://console.groq.com) (free tier available)

---

## Tech Stack

- [`groq`](https://pypi.org/project/groq/) — Groq AI inference client
- [`mss`](https://pypi.org/project/mss/) — Fast cross-platform screenshot
- [`opencv-python`](https://pypi.org/project/opencv-python/) — Image processing
- [`numpy`](https://pypi.org/project/numpy/) — Array operations
- [`python-dotenv`](https://pypi.org/project/python-dotenv/) — Environment variable management
- `tkinter` — Built-in Python GUI framework

---

## ⚠️ Important Notes

- **Never commit your `.env` file.** It is already listed in `.gitignore`.
- The app captures your **entire primary monitor** when SPACE is pressed.
- Works on macOS, Linux, and Windows.
