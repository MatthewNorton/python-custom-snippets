import os
import sys
import tkinter as tk
<<<<<<< Updated upstream:video_trimmer/src/gui.py
from tkinter import filedialog, messagebox
=======
from tkinter import filedialog, messagebox, ttk
>>>>>>> Stashed changes:video-trimmer/src/gui.py
from tkinterdnd2 import DND_FILES, TkinterDnD
from trim_video import trim_video, time_to_seconds

def drop(event):
    video_path_var.set(event.data)

def select_video_file():
    file_path = filedialog.askopenfilename(title="Select Video File", filetypes=[("MP4 files", "*.mp4")])
    video_path_var.set(file_path)

def select_save_directory():
    directory_path = filedialog.askdirectory(title="Select Save Directory")
    save_path_var.set(directory_path)

def start_trimming():
    video_path = video_path_var.get()
    try:
        start_time = time_to_seconds(start_time_var.get())
        end_time = time_to_seconds(end_time_var.get())
        save_path = save_path_var.get()

        if os.path.exists(video_path) and start_time < end_time:
            trim_video(video_path, start_time, end_time, save_path)
        else:
            tk.messagebox.showerror("Error", "Invalid inputs!")
    except ValueError:
        tk.messagebox.showerror("Error", "Invalid time format. Please ensure it's in the hh:mm:ss format.")

def open_saved_folder():
    directory = save_path_var.get()
    if os.path.exists(directory):
        if os.name == "nt":  # Windows
            os.startfile(directory)
        elif os.name == "posix":  # macOS and Linux
            os.system(f"open \"{directory}\"" if sys.platform == "darwin" else f"xdg-open \"{directory}\"")
    else:
        tk.messagebox.showwarning("Warning", "Folder doesn't exist!")

<<<<<<< Updated upstream:video_trimmer/src/gui.py
root = TkinterDnD.Tk()
root.title("Video Trimmer")

video_path_var = tk.StringVar()
tk.Label(root, text="Video Path:").pack(pady=10)

# Add drag and drop functionality to the Entry widget for video path
video_entry = tk.Entry(root, textvariable=video_path_var, width=40)
=======
# GUI Setup
root = TkinterDnD.Tk()
root.title("Video Trimmer")

notebook = ttk.Notebook(root)
notebook.pack(pady=10, padx=10, expand=True, fill=tk.BOTH)

# Single Trim Tab
single_trim_frame = ttk.Frame(notebook)
notebook.add(single_trim_frame, text='Single Trim')

video_path_var = tk.StringVar()
tk.Label(single_trim_frame, text="Video Path:").pack(pady=10)

video_entry = tk.Entry(single_trim_frame, textvariable=video_path_var, width=40)
>>>>>>> Stashed changes:video-trimmer/src/gui.py
video_entry.pack(pady=5)
video_entry.drop_target_register(DND_FILES)
video_entry.dnd_bind('<<Drop>>', drop)

<<<<<<< Updated upstream:video_trimmer/src/gui.py
tk.Button(root, text="Select Video", command=select_video_file).pack(pady=5)
=======
tk.Button(single_trim_frame, text="Select Video", command=select_video_file).pack(pady=5)
>>>>>>> Stashed changes:video-trimmer/src/gui.py

start_time_var = tk.StringVar()
tk.Label(single_trim_frame, text="Start Time (hh:mm:ss):").pack(pady=10)
tk.Entry(single_trim_frame, textvariable=start_time_var, width=20).pack(pady=5)

end_time_var = tk.StringVar()
tk.Label(single_trim_frame, text="End Time (hh:mm:ss):").pack(pady=10)
tk.Entry(single_trim_frame, textvariable=end_time_var, width=20).pack(pady=5)

save_path_var = tk.StringVar()
tk.Label(single_trim_frame, text="Save Path:").pack(pady=10)
tk.Entry(single_trim_frame, textvariable=save_path_var, width=40).pack(pady=5)
tk.Button(single_trim_frame, text="Select Save Directory", command=select_save_directory).pack(pady=5)

<<<<<<< Updated upstream:video_trimmer/src/gui.py
tk.Button(root, text="Trim Video", command=start_trimming).pack(pady=20)
tk.Button(root, text="Open Saved Folder", command=open_saved_folder).pack(pady=10)
=======
tk.Button(single_trim_frame, text="Trim Video", command=start_trimming).pack(pady=20)
tk.Button(single_trim_frame, text="Open Saved Folder", command=open_saved_folder).pack(pady=10)
>>>>>>> Stashed changes:video-trimmer/src/gui.py

root.mainloop()
