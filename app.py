import tkinter as tk
from tkinter import filedialog, messagebox
import re

class PrivacyScanner:
    def __init__(self, root):
        self.root = root
        self.root.title("Data Privacy Risk Scanner")
        self.root.geometry("800x550")

        self.text_data = ""

        tk.Label(
            root,
            text="Data Privacy Risk Scanner",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        tk.Button(
            root,
            text="Upload Text File",
            command=self.load_file
        ).pack(pady=5)

        tk.Button(
            root,
            text="Scan for Privacy Risks",
            command=self.scan
        ).pack(pady=5)

        self.output = tk.Text(root, width=95, height=25)
        self.output.pack(pady=10)

    def load_file(self):
        path = filedialog.askopenfilename(
            filetypes=[("Text Files", "*.txt")]
        )
        if not path:
            return

        with open(path, "r", errors="ignore") as f:
            self.text_data = f.read()

        messagebox.showinfo("Loaded", "File loaded successfully")

    def scan(self):
        if not self.text_data:
            messagebox.showerror("Error", "Please upload a file first")
            return

        patterns = {
            "Email Addresses": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
            "Phone Numbers": r"\b\d{10}\b",
            "API Keys / Tokens": r"(?i)(api_key|token|secret)\s*[:=]\s*\S+",
            "Credit Card Numbers": r"\b(?:\d[ -]*?){13,16}\b"
        }

        self.output.delete("1.0", tk.END)
        self.output.insert(tk.END, "Privacy Risk Scan Report\n\n")

        for label, pattern in patterns.items():
            matches = re.findall(pattern, self.text_data)
            self.output.insert(
                tk.END,
                f"{label}: {len(matches)} found\n"
            )

            for m in matches[:3]:
                self.output.insert(tk.END, f"  - {m}\n")

            self.output.insert(tk.END, "\n")

if __name__ == "__main__":
    root = tk.Tk()
    PrivacyScanner(root)
    root.mainloop()
