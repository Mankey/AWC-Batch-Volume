import os
from pydub import AudioSegment
import tkinter as tk
from tkinter import filedialog, messagebox

# --- GUI SETUP ---
root = tk.Tk()
root.title("FiveM Sound Volume Tool")
root.geometry("460x260")
root.resizable(False, False)

folder_path = tk.StringVar()
volume_change = tk.StringVar(value="-8")

def select_folder():
    path = filedialog.askdirectory(title="Select Folder Containing WAV Files")
    if path:
        folder_path.set(path)

def process_folder():
    path = folder_path.get()
    change = volume_change.get()

    if not path:
        messagebox.showerror("Error", "Please select a folder first.")
        return

    try:
        change_val = float(change)
    except ValueError:
        messagebox.showerror("Error", "Volume change must be numeric (e.g. -8 or 5).")
        return

    wav_files = [f for f in os.listdir(path) if f.lower().endswith(".wav")]
    if not wav_files:
        messagebox.showwarning("No WAV Files", "No .wav files found in this folder.")
        return

    output_folder = os.path.join(path, "adjusted")
    os.makedirs(output_folder, exist_ok=True)

    processed = 0
    for file in wav_files:
        try:
            file_path = os.path.join(path, file)
            sound = AudioSegment.from_wav(file_path)
            adjusted = sound + change_val  # Apply dB change
            out_path = os.path.join(output_folder, f"{os.path.splitext(file)[0]}_quiet.wav")
            adjusted.export(out_path, format="wav")
            processed += 1
        except Exception as e:
            print(f"Failed to process {file}: {e}")

    messagebox.showinfo("Done", f"Processed {processed} files!\nSaved in:\n{output_folder}")

# --- UI ELEMENTS ---
tk.Label(root, text="FiveM Sound Volume Adjuster", font=("Segoe UI", 13, "bold")).pack(pady=8)

tk.Label(root, text="Select folder containing exported .wav files:").pack()
tk.Entry(root, textvariable=folder_path, width=50, state="readonly").pack(pady=3)
tk.Button(root, text="Browse", command=select_folder).pack(pady=3)

tk.Label(root, text="Volume change (dB):").pack(pady=8)
tk.Entry(root, textvariable=volume_change, width=10, justify="center").pack()
tk.Label(root, text="(Use negative to lower, positive to raise)", font=("Segoe UI", 8)).pack()

tk.Button(root, text="Process Folder", command=process_folder, bg="#4CAF50", fg="white", width=20).pack(pady=15)

root.mainloop()
