Text-Reader System with Automatic Language Detection
========================================================
This Python project converts text from a file into speech. It automatically detects the language of the text and plays it aloud using your system speakers. The project uses gTTS for text-to-speech conversion, langdetect for language detection, and pygame for audio playback.

Project Overview
================
The system reads text from a file (new.txt), detects the language automatically, converts it into speech, and plays it in real time. This allows you to listen to any text in the correct language without manual configuration.

Features
========
Reads text from a file (new.txt)
Automatically detects the language of the text
Converts text to speech using Google Text-to-Speech (gTTS)
Plays audio using pygame
Deletes temporary audio files automatically
Works with multiple languages supported by gTTS

Technologies Used
=================
Python 3.10 or above
gTTS for text-to-speech
langdetect for automatic language detection
pygame for audio playback
os module for file handling

Installation
=============
Install Required Libraries
pip install gTTS langdetect pygame

How to Run
==========
Create a text file named new.txt in the project folder.
Add the text you want to convert to speech.
Run the Python script:
python audio.py

How It Works
============
Read the content of new.txt.
Check if the file is empty; if so, show a message.
Detect the language using langdetect.
Generate speech using gTTS.
Play the generated audio using pygame.
Remove the temporary audio file to keep the project folder clean.

Author
======
Neha Kumari
Computer Science Student
