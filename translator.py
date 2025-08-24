import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
import pyperclip
import pyttsx3

engine = pyttsx3.init()

def translate_text():
    text = input_text.get("1.0", tk.END).strip()
    src_lang = source_lang.get()
    tgt_lang = target_lang.get()

    if not text:
        messagebox.showwarning("Input Required", "Please enter text to translate.")
        return

    try:
        translated = GoogleTranslator(source=src_lang, target=tgt_lang).translate(text)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)
    except Exception as e:
        messagebox.showerror("Error", f"Translation failed: {str(e)}")

def copy_text():
    text = output_text.get("1.0", tk.END).strip()
    pyperclip.copy(text)
    messagebox.showinfo("Copied", "Translated text copied to clipboard!")

def speak_text():
    text = output_text.get("1.0", tk.END).strip()
    if text:
        engine.say(text)
        engine.runAndWait()

# Tkinter GUI
root = tk.Tk()
root.title("🌍 Language Translator")
root.geometry("600x500")

languages = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "hi": "Hindi",
    "zh-CN": "Chinese"
}

tk.Label(root, text="Enter Text:", font=("Arial", 12)).pack(pady=5)
input_text = tk.Text(root, height=5, width=70)
input_text.pack(pady=5)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Source Language:").grid(row=0, column=0, padx=5)
source_lang = ttk.Combobox(frame, values=list(languages.keys()), width=10)
source_lang.set("en")
source_lang.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Target Language:").grid(row=0, column=2, padx=5)
target_lang = ttk.Combobox(frame, values=list(languages.keys()), width=10)
target_lang.set("es")
target_lang.grid(row=0, column=3, padx=5)

tk.Button(root, text="Translate", command=translate_text, bg="blue", fg="white", font=("Arial", 12)).pack(pady=10)

tk.Label(root, text="Translated Text:", font=("Arial", 12)).pack(pady=5)
output_text = tk.Text(root, height=5, width=70, bg="#f5f5f5")
output_text.pack(pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="📋 Copy", command=copy_text, bg="gray", fg="white").grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="🔊 Speak", command=speak_text, bg="green", fg="white").grid(row=0, column=1, padx=10)

root.mainloop()
