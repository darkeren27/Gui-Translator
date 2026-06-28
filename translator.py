from deep_translator import GoogleTranslator
import tkinter as tk
from tkinter import ttk, messagebox

class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Translator")
        self.root.geometry("400x300")

        # Initialize translator
        self.translator = GoogleTranslator()
        self.languages_dict = self.translator.get_supported_languages(as_dict=True)
        self.languages_list = sorted(list(self.languages_dict.keys()))

        # Create icon-like button
        self.create_icon_button()

        # Create input field
        self.input_label = tk.Label(root, text="Enter text to translate:")
        self.input_label.pack(pady=5)
        self.input_text = tk.Text(root, height=3, width=40)
        self.input_text.pack()

        # Language selection
        selection_frame = tk.Frame(root)
        selection_frame.pack(pady=10)

        # Source language
        source_frame = tk.Frame(selection_frame)
        source_frame.pack(side=tk.LEFT, padx=10)
        self.source_label = tk.Label(source_frame, text="Source language:")
        self.source_label.pack()
        
        self.source_combo = ttk.Combobox(source_frame, values=["auto"] + self.languages_list)
        self.source_combo.set("auto")
        self.source_combo.pack()

        # Target language
        target_frame = tk.Frame(selection_frame)
        target_frame.pack(side=tk.LEFT, padx=10)
        self.target_label = tk.Label(target_frame, text="Target language:")
        self.target_label.pack()
        
        self.target_combo = ttk.Combobox(target_frame, values=self.languages_list)
        self.target_combo.set("tamil")
        self.target_combo.pack()

        # Translate button
        self.translate_button = tk.Button(root, text="Translate", command=self.translate, bg="#4285F4", fg="white", font=("Arial", 10, "bold"))
        self.translate_button.pack(pady=10)

        # Output field
        self.output_label = tk.Label(root, text="Translated text:")
        self.output_label.pack()
        self.output_text = tk.Text(root, height=3, width=40, state='disabled')
        self.output_text.pack()

    def create_icon_button(self):
        # Create a box icon-like button with "A" and "文" to mimic Google Translate
        icon_frame = tk.Frame(self.root, bg="#4285F4", width=40, height=40, bd=2, relief="raised")
        icon_frame.pack(pady=5)
        icon_label = tk.Label(
            icon_frame,
            text="A 文",
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#4285F4",
            width=5,
            height=2
        )
        icon_label.pack()
        # Optional: Bind click to show info
        icon_label.bind("<Button-1>", lambda event: messagebox.showinfo("Translator", "Language Translator"))

    def translate(self):
        text = self.input_text.get("1.0", tk.END).strip()
        source_lang_name = self.source_combo.get().strip().lower()
        target_lang_name = self.target_combo.get().strip().lower()

        if not text:
            messagebox.showerror("Error", "Please enter text to translate.")
            return

        try:
            # Get codes from names
            source_code = "auto" if source_lang_name == "auto" else self.languages_dict.get(source_lang_name)
            target_code = self.languages_dict.get(target_lang_name)

            if not source_code:
                messagebox.showerror("Error", f"Invalid source language: {source_lang_name}")
                return
            if not target_code:
                messagebox.showerror("Error", f"Invalid target language: {target_lang_name}")
                return

            self.translator.source = source_code
            self.translator.target = target_code
            translated = self.translator.translate(text)
            
            self.output_text.config(state='normal')
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, translated)
            self.output_text.config(state='disabled')
        except Exception as e:
            messagebox.showerror("Error", f"Translation failed: {str(e)}")

if __name__ == "__main__":
    print("Starting Translator App...")
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()