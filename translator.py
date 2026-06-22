import customtkinter as ctk
from tkinter import messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
from playsound import playsound
import os
import pyperclip

# ----------------------------
# Window Setup
# ----------------------------
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("AI Language Translator")
app.geometry("1000x650")

languages = [
    "english", "telugu", "hindi", "tamil", "kannada",
    "malayalam", "marathi", "gujarati", "bengali",
    "punjabi", "urdu", "arabic", "french", "spanish",
    "german", "italian", "japanese", "korean",
    "chinese (simplified)", "russian", "portuguese",
    "dutch", "greek", "turkish", "thai", "vietnamese",
    "indonesian", "polish", "swedish", "norwegian",
    "danish", "finnish", "ukrainian", "romanian",
    "hungarian", "czech", "slovak", "croatian",
    "serbian", "bulgarian", "persian", "hebrew",
    "latin", "afrikaans", "swahili", "nepali",
    "sinhala", "filipino", "mongolian"
]

# ----------------------------
# Functions
# ----------------------------

def translate_text():
    try:
        text = input_box.get("1.0", "end").strip()

        if text == "":
            messagebox.showwarning(
                "Warning",
                "Please enter some text."
            )
            return

        target_lang = language_combo.get()

        translated = GoogleTranslator(
            source="auto",
            target=target_lang
        ).translate(text)

        output_box.delete("1.0", "end")
        output_box.insert("end", translated)

        with open("history.txt", "a", encoding="utf-8") as file:
            file.write(
                f"Input: {text}\n"
                f"Language: {target_lang}\n"
                f"Output: {translated}\n"
                f"{'-'*50}\n"
            )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )

def speak_translation():

    text = output_box.get("1.0", "end").strip()

    if not text:
        messagebox.showwarning(
            "Warning",
            "No translated text available."
        )
        return

    try:

        language = language_combo.get()

        lang_map = {
            "english": "en",
            "telugu": "te",
            "hindi": "hi",
            "tamil": "ta",
            "kannada": "kn",
            "malayalam": "ml",
            "marathi": "mr",
            "gujarati": "gu",
            "bengali": "bn",
            "punjabi": "pa",
            "urdu": "ur",
            "arabic": "ar",
            "french": "fr",
            "spanish": "es",
            "german": "de",
            "italian": "it",
            "japanese": "ja",
            "korean": "ko",
            "russian": "ru",
            "portuguese": "pt"
        }

        code = lang_map.get(language, "en")

        tts = gTTS(
            text=text,
            lang=code,
            slow=False
        )

        filename = "speech.mp3"

        tts.save(filename)

        playsound(filename)

        os.remove(filename)

    except Exception as e:

        messagebox.showerror(
            "Speech Error",
            str(e)
        )

def copy_translation():
    text = output_box.get("1.0", "end").strip()

    if text:
        pyperclip.copy(text)
        messagebox.showinfo(
            "Copied",
            "Translation copied successfully!"
        )


def clear_all():
    input_box.delete("1.0", "end")
    output_box.delete("1.0", "end")


def toggle_mode():
    current = ctk.get_appearance_mode()

    if current == "Dark":
        ctk.set_appearance_mode("Light")
    else:
        ctk.set_appearance_mode("Dark")


def show_history():
    try:
        with open(
            "history.txt",
            "r",
            encoding="utf-8"
        ) as file:

            history_window = ctk.CTkToplevel(app)
            history_window.title("Translation History")
            history_window.geometry("700x500")

            textbox = ctk.CTkTextbox(
                history_window,
                width=650,
                height=450
            )

            textbox.pack(
                padx=20,
                pady=20
            )

            textbox.insert(
                "end",
                file.read()
            )

    except FileNotFoundError:
        messagebox.showinfo(
            "History",
            "No history found."
        )

# ----------------------------
# Heading
# ----------------------------

title = ctk.CTkLabel(
    app,
    text="AI Language Translator",
    font=("Arial", 28, "bold")
)

title.pack(pady=20)

# ----------------------------
# Input Section
# ----------------------------

input_label = ctk.CTkLabel(
    app,
    text="Enter Text"
)

input_label.pack()

input_box = ctk.CTkTextbox(
    app,
    width=850,
    height=120
)

input_box.pack(pady=10)

# ----------------------------
# Language Dropdown
# ----------------------------

language_combo = ctk.CTkComboBox(
    app,
    values=languages,
    width=250
)

language_combo.pack(pady=10)

language_combo.set("telugu")

# ----------------------------
# Buttons Frame
# ----------------------------

button_frame = ctk.CTkFrame(app)

button_frame.pack(pady=15)

translate_btn = ctk.CTkButton(
    button_frame,
    text="Translate",
    command=translate_text
)

translate_btn.grid(
    row=0,
    column=0,
    padx=10
)

copy_btn = ctk.CTkButton(
    button_frame,
    text="Copy",
    command=copy_translation
)

copy_btn.grid(
    row=0,
    column=1,
    padx=10
)

speak_btn = ctk.CTkButton(
    button_frame,
    text="Speak",
    command=speak_translation
)

speak_btn.grid(
    row=0,
    column=2,
    padx=10
)

clear_btn = ctk.CTkButton(
    button_frame,
    text="Clear",
    command=clear_all
)

clear_btn.grid(
    row=0,
    column=3,
    padx=10
)

history_btn = ctk.CTkButton(
    button_frame,
    text="History",
    command=show_history
)

history_btn.grid(
    row=0,
    column=4,
    padx=10
)

mode_btn = ctk.CTkButton(
    button_frame,
    text="Dark / Light",
    command=toggle_mode
)

mode_btn.grid(
    row=0,
    column=5,
    padx=10
)

# ----------------------------
# Output Section
# ----------------------------

output_label = ctk.CTkLabel(
    app,
    text="Translated Output"
)

output_label.pack()

output_box = ctk.CTkTextbox(
    app,
    width=850,
    height=120
)

output_box.pack(pady=10)

# ----------------------------
# Run Application
# ----------------------------

app.mainloop()