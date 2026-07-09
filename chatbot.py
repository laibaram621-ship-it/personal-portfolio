import gradio as gr
import re
import random
from datetime import datetime

# === DATA ===
jokes = [
    "😂 Why do programmers prefer dark mode? Because light attracts bugs!",
    "🤣 I told my PC a joke... it froze from laughing!"
]

quotes = [
    "💪 Believe in yourself and keep building!",
    "🔥 Success is built one line of code at a time!",
    "🚀 Keep going, you're improving every day!"
]

# === CORE AI ===
def chat(msg):
    msg = msg.strip()

    # Math solver
    if re.match(r'^[\d\s\+\-\*\/\%\(\)\.]+$', msg):
        try:
            return f"🧮 Result: {eval(msg)}"
        except:
            return "⚠️ Invalid math expression"

    m = msg.lower()

    if any(x in m for x in ["hi", "hello", "hey"]):
        return "👋 Hello! I'm your Ultra Modern AI Assistant"

    if "sad" in m:
        return "😔 I'm here for you ❤️ Stay strong"

    if "happy" in m:
        return "😄 That's amazing! Keep smiling ✨"

    if "time" in m:
        return "⏰ " + datetime.now().strftime("%H:%M:%S")

    if "joke" in m:
        return random.choice(jokes)

    if "quote" in m:
        return random.choice(quotes)

    if "help" in m:
        return """
🤖 AI FEATURES:

✔ Smart Chat AI  
✔ Math Solver 🧮  
✔ Jokes 😂  
✔ Quotes 💪  
✔ Time ⏰  
✔ Mood Detection 😊😢  

👉 Just type anything!
"""

    return random.choice([
        "🤔 Hmm... interesting!",
        "👂 I'm listening carefully...",
        "😊 Tell me more...",
        "💡 Go ahead..."
    ])

# === BIG UI BUTTON FUNCTIONS ===
def joke(): return random.choice(jokes)
def quote(): return random.choice(quotes)
def time(): return "⏰ " + datetime.now().strftime("%H:%M:%S")

# === ULTRA MODERN CSS ===
css = """
body {
    background: radial-gradient(circle at top, #0f0c29, #302b63, #24243e);
    color: white;
    font-family: Arial;
}

/* TITLE */
h1 {
    text-align: center;
    font-size: 45px;
    color: #00f5ff;
    text-shadow: 0 0 30px #00f5ff;
}

/* MAIN APP CONTAINER */
.gradio-container {
    background: rgba(255,255,255,0.05) !important;
    backdrop-filter: blur(18px);
    border-radius: 25px;
    padding: 30px;
}

/* BIG INPUT BOX */
textarea {
    background: rgba(0,0,0,0.5) !important;
    color: #00f5ff !important;
    border: 2px solid #00f5ff !important;
    border-radius: 18px !important;
    font-size: 18px !important;
    padding: 18px !important;
    min-height: 140px !important;
    box-shadow: 0 0 25px rgba(0,245,255,0.3);
}

/* OUTPUT BOX (BIG TOO) */
.gr-textbox {
    background: rgba(0,0,0,0.4) !important;
    color: white !important;
    border: 2px solid #7f00ff !important;
    border-radius: 18px !important;
    min-height: 180px !important;
    font-size: 16px !important;
    box-shadow: 0 0 25px rgba(127,0,255,0.3);
}

/* BUTTONS */
button {
    background: linear-gradient(90deg, #00f5ff, #7f00ff) !important;
    color: black !important;
    font-weight: bold;
    border-radius: 15px !important;
    padding: 12px 20px !important;
    font-size: 16px !important;
    box-shadow: 0 0 20px #00f5ff;
    transition: 0.3s;
}

button:hover {
    transform: scale(1.08);
}

/* SIDE BOX STYLE */
.gr-box {
    border-radius: 20px !important;
    border: 1px solid rgba(0,245,255,0.5) !important;
    box-shadow: 0 0 25px rgba(0,245,255,0.4);
    background: rgba(255,255,255,0.03) !important;
}
"""

# === UI LAYOUT ===
with gr.Blocks(css=css) as demo:

    gr.Markdown("""
    # 🤖 Ultra Modern AI Chatbot
    ### ✨ Big UI • Smart AI • Futuristic Design
    """)

    with gr.Row():

        # LEFT PANEL (TOOLS)
        with gr.Column(scale=1):
            gr.Markdown("## 📌 AI Tools")

            gr.Markdown("""
            ✔ Chat AI  
            ✔ Math Solver 🧮  
            ✔ Jokes 😂  
            ✔ Quotes 💪  
            ✔ Time ⏰  
            ✔ Mood AI 😊  
            """)

            btn1 = gr.Button("😂 Joke", size="lg")
            btn2 = gr.Button("💪 Quote", size="lg")
            btn3 = gr.Button("⏰ Time", size="lg")

            side_output = gr.Textbox(label="Tool Output", lines=6)

        # RIGHT PANEL (MAIN CHAT BIG AREA)
        with gr.Column(scale=2):

            inp = gr.Textbox(
                label="💬 Ask Anything (AI Chat Box)",
                placeholder="Type your message here...",
                lines=6
            )

            out = gr.Textbox(
                label="🤖 AI Response",
                lines=8
            )

            btn = gr.Button("🚀 Send Message", size="lg")

            btn.click(chat, inputs=inp, outputs=out)

            btn1.click(joke, outputs=side_output)
            btn2.click(quote, outputs=side_output)
            btn3.click(time, outputs=side_output)

demo.launch()