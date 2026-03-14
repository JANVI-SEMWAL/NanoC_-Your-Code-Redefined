import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import scrolledtext
import subprocess

# Run phase scripts
def run_phase(script_name):
    source_code = input_box.get("1.0", "end")

    result = subprocess.run(
        ["python", script_name],
        input=source_code,
        capture_output=True,
        text=True
    )

    output_box.delete("1.0", "end")
    output_box.insert("end", result.stdout)


# ===== WINDOW =====
app = ttk.Window(themename="darkly") 
app.title("Mini Compiler IDE")
app.geometry("1000x700")

# ===== TITLE =====
title = ttk.Label(
    app,
    text="Mini Compiler IDE",
    font=("Helvetica", 28, "bold"),
    bootstyle="info"
)
title.pack(pady=15)

# ===== INPUT LABEL =====
ttk.Label(
    app,
    text="Source Code",
    font=("Arial", 14),
    bootstyle="warning"
).pack()

# ===== INPUT BOX =====
input_box = scrolledtext.ScrolledText(
    app,
    width=110,
    height=10,
    font=("Consolas", 12),
    bg="#1e1e1e",
    fg="white",
    insertbackground="white"
)
input_box.pack(pady=10)

# ===== BUTTON FRAME =====
btn_frame = ttk.Frame(app)
btn_frame.pack(pady=15)

buttons = [
    ("Lexical", "lexer.py"),
    ("Syntax", "syntax.py"),
    ("Semantic", "semantic.py"),
    ("Intermediate", "intermediate.py"),
    ("Optimize", "optimize.py"),
    ("Target Code", "target.py"),
]

for text, script in buttons:
    ttk.Button(
        btn_frame,
        text=text,
        bootstyle="success-outline",
        width=18,
        command=lambda s=script: run_phase(s)
    ).pack(side="left", padx=6)

# ===== OUTPUT LABEL =====
ttk.Label(
    app,
    text="Output",
    font=("Arial", 14),
    bootstyle="danger"
).pack()

# ===== OUTPUT BOX =====
output_box = scrolledtext.ScrolledText(
    app,
    width=110,
    height=12,
    font=("Consolas", 12),
    bg="#1e1e1e",
    fg="#00ff9c",
    insertbackground="white"
)
output_box.pack(pady=10)

app.mainloop()