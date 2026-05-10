from tkinter import *
from tkinter import ttk
from deep_translator import GoogleTranslator

# Translate function
def translate_text():
    input_text = text_input.get("1.0", END)

    src_lang = source_lang.get()
    dest_lang = target_lang.get()

    try:
        translated = GoogleTranslator(
            source=src_lang,
            target=dest_lang
        ).translate(input_text)

        output_text.delete("1.0", END)
        output_text.insert(END, translated)

    except Exception as e:
        output_text.delete("1.0", END)
        output_text.insert(END, str(e))

# Main window
root = Tk()
root.title("Language Translation Tool")
root.geometry("700x500")
root.config(bg="lightblue")

# Languages
language_names = [
    "english",
    "hindi",
    "telugu",
    "french",
    "german",
    "spanish"
]

# Title
title = Label(
    root,
    text="AI Language Translator",
    font=("Arial", 20, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

# Input Label
Label(root, text="Enter Text:", bg="lightblue").pack()

# Input Box
text_input = Text(root, height=8, width=70)
text_input.pack(pady=10)

# Source Language
Label(root, text="Source Language:", bg="lightblue").pack()

source_lang = ttk.Combobox(root, values=language_names, width=30)
source_lang.set("english")
source_lang.pack(pady=5)

# Target Language
Label(root, text="Target Language:", bg="lightblue").pack()

target_lang = ttk.Combobox(root, values=language_names, width=30)
target_lang.set("hindi")
target_lang.pack(pady=5)

# Translate Button
Button(
    root,
    text="Translate",
    command=translate_text,
    bg="green",
    fg="white"
).pack(pady=15)

# Output Label
Label(root, text="Translated Text:", bg="lightblue").pack()

# Output Box
output_text = Text(root, height=8, width=70)
output_text.pack(pady=10)

# Run app
root.mainloop()