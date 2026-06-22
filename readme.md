# AI Language Translator

## Overview

AI Language Translator is a Python-based desktop application that translates text into multiple languages using Google Translate. The application provides a modern graphical user interface built with CustomTkinter and includes speech output functionality.

## Features

* Multi-language text translation
* Modern CustomTkinter user interface
* Automatic source language detection
* Text-to-Speech support using Google Text-to-Speech (gTTS)
* Copy translated text to clipboard
* Translation history storage
* Dark and Light mode support
* Support for 50+ languages

## Technologies Used

* Python
* CustomTkinter
* Deep Translator
* Google Text-to-Speech (gTTS)
* Pyperclip
* SpeechRecognition

## Project Structure

Language Translator/

├── translator.py

├── history.txt

├── requirements.txt

└── README.md

## Installation

### Clone the Repository

```bash
git clone <repository-url>
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Run the Project

```bash
python translator.py
```

## Supported Features

### Translation

Translate text into multiple languages including:

* English
* Telugu
* Hindi
* Tamil
* Kannada
* Malayalam
* French
* Spanish
* German
* Japanese
* Korean
* Russian
* And many more

### Text-to-Speech

Listen to translated text using Google Text-to-Speech.

### Translation History

All translations are automatically stored in:

```text
history.txt
```

### Copy Translation

Copy translated output directly to the clipboard.

### Dark/Light Mode

Switch between dark and light themes for a better user experience.

## Future Enhancements

* Voice-to-Text translation
* Language search functionality
* Save translations as PDF
* Translation favorites/bookmarks
* AI-powered translation suggestions

## Author

Mounika