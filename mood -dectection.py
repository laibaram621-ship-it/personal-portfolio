import tkinter as tk
import speech_recognition as sr
import pyttsx3
import datetime
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt

# === Global mood counts ===
mood_counts = {
    "happy": 0,
    "sad": 0,
    "angry": 0,
    "other": 0
}

# Text-to-speech engine setup
engine = pyttsx3.init()
engine.setProperty('rate', 150)

# === Functions ===
def get_mood_response(message):
    message = message.lower()
    if "happy" in message:
        mood_counts["happy"] += 1
        chat_area.config(bg="#d4fcd4")  # Light green
        return "I'm glad to hear that! 😊"
    elif "sad" in message:
        mood_counts["sad"] += 1
        chat_area.config(bg="#d0e7f9")  # Light blue
        return "I'm sorry to hear that. Hope things get better soon."
    elif "angry" in message:
        mood_counts["angry"] += 1
        chat_area.config(bg="#fcdcdc")  # Light red
        return "Take a deep breath. Try to stay calm."
    else:
        mood_counts["other"] += 1
        chat_area.config(bg="#f0f0f0")  # Neutral gray
        return "Thanks for sharing how you feel."

def speak(text):
    engine.say(text)
    engine.runAndWait()

def save_to_file(user_msg, bot_msg):
    with open("chat_history.txt", "a", encoding='utf-8') as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] You: {user_msg}\n")
        file.write(f"[{timestamp}] Bot: {bot_msg}\n\n")

def send_message():
    user_msg = entry.get()
    if user_msg.strip() == "":
        return

    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "You: " + user_msg + "\n")
    bot_response = get_mood_response(user_msg)
    chat_area.insert(tk.END, "Bot: " + bot_response + "\n\n")
    chat_area.config(state=tk.DISABLED)
    chat_area.see(tk.END)  # Scroll down
    entry.delete(0, tk.END)

    speak(bot_response)
    save_to_file(user_msg, bot_response)

def listen_voice():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        entry.delete(0, tk.END)
        chat_area.config(state=tk.NORMAL)
        chat_area.insert(tk.END, "🎙 Listening... Please speak.\n")
        chat_area.config(state=tk.DISABLED)
        root.update()

        try:
            audio = r.listen(source, timeout=5)
            user_msg = r.recognize_google(audio)
            entry.insert(0, user_msg)
            send_message()
        except sr.UnknownValueError:
            chat_area.config(state=tk.NORMAL)
            chat_area.insert(tk.END, "Could not understand audio.\n\n")
            chat_area.config(state=tk.DISABLED)
        except sr.RequestError:
            chat_area.config(state=tk.NORMAL)
            chat_area.insert(tk.END, "Speech service unavailable.\n\n")
            chat_area.config(state=tk.DISABLED)
        except sr.WaitTimeoutError:
            chat_area.config(state=tk.NORMAL)
            chat_area.insert(tk.END, "No speech detected.\n\n")
            chat_area.config(state=tk.DISABLED)

def show_pie_chart():
    labels = list(mood_counts.keys())
    sizes = list(mood_counts.values())
    colors = ['#d4fcd4', '#d0e7f9', '#fcdcdc', '#f0f0f0']
    explode = [0.1 if size > 0 else 0 for size in sizes]

    plt.figure(figsize=(6,6))
    plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
            startangle=90, explode=explode, pctdistance=0.85)
    plt.axis('equal')
    plt.title("Mood Distribution")
    plt.show()

# === GUI Setup ===
root = tk.Tk()
root.title("Advanced Mood-Based AI Chatbot")
root.geometry("500x600")

chat_area = tk.Text(root, height=25, width=60, state=tk.DISABLED, bg="#ccf2f4")
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

bottom_frame = tk.Frame(root)
bottom_frame.pack(fill=tk.X, padx=10, pady=5)

entry = tk.Entry(bottom_frame, width=40)
entry.pack(side=tk.LEFT, expand=True, fill=tk.X)

send_button = tk.Button(bottom_frame, text="Send", command=send_message,
                        bg="#87CEEB", fg="black", font=("Helvetica", 9, "bold"),
                        activebackground="#00BFFF", activeforeground="white",
                        relief=tk.RAISED, bd=2, cursor="hand2", width=8)
send_button.pack(side=tk.RIGHT, padx=(5, 0))

voice_button = tk.Button(root, text="🎤 Speak", command=listen_voice,
                         bg="#b3e6ff", fg="black", font=("Helvetica", 10, "bold"),
                         activebackground="#99ddff", bd=2, cursor="hand2")
voice_button.pack(pady=(0, 10))

chart_button = tk.Button(root, text="Show Mood Chart", command=show_pie_chart,
                         bg="#87CEEB", fg="black", font=("Helvetica", 10, "bold"),
                         activebackground="#00BFFF", bd=2, cursor="hand2")
chart_button.pack(pady=(0, 10))

root.mainloop()
