from gtts import gTTS
import os
import time

# Voice map: (language, tld, slow_flag, spoken_label)
voice_map = {
    '1': ('en', 'com', False, 'Male voice'),          # US male
    '2': ('en', 'co.uk', False, 'Female voice'),      # UK female
    '3': ('en', 'com', True, 'Horror voice'),         # US slow
    '4': ('en', 'co.in', False, 'Energetic male voice') # Indian accent
}

# Rate map: (slow_flag, spoken_rate_label)
rate_map = {
    '1': (True, 'Slow speed'),
    '2': (False, 'Normal speed'),
}

# 🎤 Voice selection
print("Choose a voice style:")
print("1. Male – Deep (US)")
print("2. Female – Soft (UK)")
print("3. Female – Horror style (slow)")
print("4. Male – Energetic (India)")
voice_choice = input("Enter voice choice number (1-4): ").strip()
language, tld, slow_from_voice, voice_label = voice_map.get(voice_choice, ('en', 'com', False, 'Default voice'))

# 🎚️ Rate selection
print("\nChoose speaking rate:")
print("1. Slow")
print("2. Normal")
rate_choice = input("Enter rate choice number (1-2): ").strip()
slow_override, rate_label = rate_map.get(rate_choice, (False, 'Normal speed'))

# Final speed decision (user overrides voice’s default slow)
slow_flag = slow_override

# 📝 Text input
text = input("\nEnter the text you want to speak: ")

# 🎙️ Step 1: Announce selected settings
intro_text = f"You selected {voice_label} with {rate_label}"
tts_intro = gTTS(text=intro_text, lang='en')
intro_file = "intro.mp3"
tts_intro.save(intro_file)
os.startfile(intro_file)
time.sleep(3)

# 🎤 Step 2: Speak the actual user text in selected voice + rate
tts = gTTS(text=text, lang=language, tld=tld, slow=slow_flag)
filename = "output_voice.mp3"
tts.save(filename)
os.startfile(filename)

# ✅ Optional: Delete files after playback (if needed)
# os.remove(intro_file)
# os.remove(filename)
