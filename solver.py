import os
import mss
import cv2
import numpy as np
import tkinter as tk
from threading import Thread
import time
import base64
from groq import Groq
from dotenv import load_dotenv

# ================= CONFIGURATION =================
load_dotenv()  # Load variables from .env file
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_ID = "llama-3.2-11b-vision-preview"  # Using the stable 11B Vision model
# =================================================

class VisionAssistant:
    def __init__(self):
        print("--- INITIALIZING VISION ASSISTANT ---")
        try:
            self.client = Groq(api_key=GROQ_API_KEY)
            print("1. Connected to Groq AI!")
        except Exception as e:
            print(f"   -> ERROR: {e}")
            return

        self.root = tk.Tk()
        self.root.title("Vision Assistant")
        
        # Window Settings
        self.root.overrideredirect(True) 
        self.root.attributes('-topmost', True)
        self.root.configure(bg='#1a1a1a')
        
        self.current_alpha = 0.9
        self.root.attributes('-alpha', self.current_alpha)
        
        # Center Window
        screen_width = self.root.winfo_screenwidth()
        window_width = 700
        x_pos = int((screen_width / 2) - (window_width / 2))
        self.root.geometry(f"{window_width}x220+{x_pos}+50")

        # --- THE MODES ---
        # This dictionary stores the prompts for each mode
        self.modes = {
            "Tutor": "You are an expert tutor. Look at the image, identify the problem, and provide a step-by-step hint or conceptual explanation to help the user solve it themselves. Do NOT give the final answer.",
            "Summarize": "You are a reading assistant. Extract the main ideas from the text in this image and provide a concise, 2-3 sentence summary.",
            "Extract Text": "You are a transcription tool. Read the image and output all the visible text exactly as it appears so the user can copy it. Do not add any conversational filler.",
            "Direct Solve": "Look at the image. Identify the question. Output ONLY the correct option letter (e.g. A, B, C, D) or the exact number. Do NOT write sentences. Do NOT explain."
        }
        self.mode_names = list(self.modes.keys())
        self.current_mode_index = 0

        # Main Text Area
        self.label = tk.Label(self.root, 
                              text=f"READY ({self.mode_names[self.current_mode_index]} Mode).\nPress 'SPACE' to scan.", 
                              font=("Arial", 14), 
                              fg="#00ff00", bg="#1a1a1a", 
                              wraplength=680, justify="left")
        self.label.pack(pady=40, padx=20, fill="both", expand=True)
        
        self.root.bind("<space>", self.run_scan)
        
        # --- BUTTONS ---
        
        # 1. Close Button
        close_btn = tk.Button(self.root, text="X", command=self.root.destroy, 
                              bg="#ff4444", fg="white", highlightbackground="#1a1a1a", width=3)
        close_btn.place(x=window_width-40, y=5)

        # 2. Opacity Button
        self.opacity_btn = tk.Button(self.root, text="Opacity: 90%", command=self.toggle_opacity, 
                                     bg="#4444ff", fg="white", highlightbackground="#1a1a1a")
        self.opacity_btn.place(x=10, y=5)

        # 3. Mode Toggle Button
        self.mode_btn = tk.Button(self.root, text=f"Mode: {self.mode_names[self.current_mode_index]}", 
                                  command=self.toggle_mode, bg="#ff9900", fg="black", highlightbackground="#1a1a1a")
        self.mode_btn.place(x=120, y=5)

    def toggle_opacity(self):
        if self.current_alpha > 0.7: self.current_alpha = 0.7
        elif self.current_alpha > 0.4: self.current_alpha = 0.4
        else: self.current_alpha = 0.9
            
        self.root.attributes('-alpha', self.current_alpha)
        self.opacity_btn.config(text=f"Opacity: {int(self.current_alpha*100)}%")

    def toggle_mode(self):
        # Move to the next mode, or loop back to the start
        self.current_mode_index = (self.current_mode_index + 1) % len(self.mode_names)
        new_mode = self.mode_names[self.current_mode_index]
        self.mode_btn.config(text=f"Mode: {new_mode}")
        self.update_ui(f"Switched to {new_mode} Mode.\nPress 'SPACE' to scan.", "#00ff00")

    def run_scan(self, event=None):
        self.label.config(text="Analyzing screen...", fg="yellow")
        thread = Thread(target=self.process_vision)
        thread.daemon = True
        thread.start()

    def process_vision(self):
        try:
            with mss.mss() as sct:
                monitor = sct.monitors[1]
                sct_img = sct.grab(monitor)
                img = np.array(sct_img)
                img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

            _, buffer = cv2.imencode('.jpg', img)
            base64_image = base64.b64encode(buffer).decode('utf-8')

            # Get the instructions for the currently selected mode
            current_mode_name = self.mode_names[self.current_mode_index]
            ai_instructions = self.modes[current_mode_name]

            chat_completion = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": ai_instructions},
                            {
                                "type": "image_url",
                                "image_url": {"url": f"data:image/jpeg;base64,{base64_image}"},
                            },
                        ],
                    }
                ],
                model=MODEL_ID,
                temperature=0.2, # Added slight temperature for better natural language in Tutor mode
                max_tokens=250 # Increased so Tutor/Extract modes have room to write
            )

            answer = chat_completion.choices[0].message.content
            self.update_ui(f"{answer}", "white")

        except Exception as e:
            self.update_ui(f"Error: {e}", "red")

    def update_ui(self, text, color):
        def _update_label(*args: object) -> None:
            self.label.config(text=text, fg=color)
        self.root.after(0, _update_label)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = VisionAssistant()
    app.run()