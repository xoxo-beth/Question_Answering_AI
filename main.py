
import tkinter as tk
from tkinter import ttk, scrolledtext
from threading import Thread
from dotenv import load_dotenv
from google import genai
import os

# Load the API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Connect to Gemini
client = genai.Client(api_key=api_key) if api_key else None


# Get an answer from Gemini
def get_answer(question):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=question
        )

        answer = response.text or "The AI returned an empty response."

    except Exception as error:
        answer = f"Error: {error}"

    window.after(0, display_answer, answer)


# Send the user's question
def send_question():
    question = question_entry.get().strip()

    if not question:
        return

    if not client:
        display_answer("Please add your Gemini API key to the .env file.")
        return

    chat_area.config(state="normal")
    chat_area.insert(tk.END, f"\nYou: {question}\n")
    chat_area.insert(tk.END, "AI: Thinking...\n")
    chat_area.config(state="disabled")

    question_entry.delete(0, tk.END)

    Thread(
        target=get_answer,
        args=(question,),
        daemon=True
    ).start()


# Display the answer
def display_answer(answer):
    chat_area.config(state="normal")
    chat_area.insert(tk.END, f"{answer}\n")
    chat_area.insert(tk.END, "-" * 60 + "\n")
    chat_area.config(state="disabled")
    chat_area.see(tk.END)


# Create the application window
window = tk.Tk()
window.title("Question Answering AI")
window.geometry("750x550")
window.configure(bg="#f0f2f5")

# Heading
heading = tk.Label(
    window,
    text="QUESTION ANSWERING AI",
    font=("Arial", 20, "bold"),
    bg="#f0f2f5",
    fg="#1a237e"
)
heading.pack(pady=15)

# Chat area
chat_area = scrolledtext.ScrolledText(
    window,
    wrap=tk.WORD,
    font=("Arial", 11),
    width=80,
    height=22,
    state="disabled"
)
chat_area.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

# Input section
input_frame = tk.Frame(window, bg="#f0f2f5")
input_frame.pack(padx=20, pady=15, fill=tk.X)

question_entry = ttk.Entry(
    input_frame,
    font=("Arial", 12)
)
question_entry.pack(
    side=tk.LEFT,
    fill=tk.X,
    expand=True,
    padx=(0, 10)
)

send_button = ttk.Button(
    input_frame,
    text="Send",
    command=send_question
)
send_button.pack(side=tk.RIGHT)

# Press Enter to send
question_entry.bind(
    "<Return>",
    lambda event: send_question()
)

# Welcome message
display_answer(
    "Hello! I am your AI assistant. Ask me any question."
)

# Run the application
window.mainloop()
