from gtts import gTTS
from langdetect import detect
import pygame
import os
file_name = "new.txt"
try:
    with open(file_name, "r", encoding="utf-8") as file:
        text = file.read().strip()
    if text:
        print("Text found:\n")
        print(text)
        lang = detect(text)
        print(f"\nDetected language: {lang}")
        tts = gTTS(text=text, lang=lang)
        tts.save("output.mp3")
        pygame.mixer.init()
        pygame.mixer.music.load("output.mp3")
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            continue
        os.remove("output.mp3")
        pygame.mixer.quit()
    else:
        print("The file is empty.")
except FileNotFoundError:
    print("new.txt not found. Please create the file first.")