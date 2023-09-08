import os
import tkinter as tk
from tkinter import filedialog
from tkinter import messagebox
from trim_video import trim_video, time_to_seconds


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
            # You can use a tkinter messagebox to inform the user of invalid inputs
            tk.messagebox.showerror("Error", "Invalid inputs!")

    except ValueError:
        # If there's an error in time conversion, show an error message
        tk.messagebox.showerror("Error", "Invalid time format. Please ensure it's in the hh:mm:ss format.")


root = tk.Tk()
root.title("Video Trimmer")

# Create and layout widgets
video_path_var = tk.StringVar()
tk.Label(root, text="Video Path:").pack(pady=10)
tk.Entry(root, textvariable=video_path_var, width=40).pack(pady=5)
tk.Button(root, text="Select Video", command=select_video_file).pack(pady=5)

start_time_var = tk.StringVar()
tk.Label(root, text="Start Time (hh:mm:ss):").pack(pady=10)
tk.Entry(root, textvariable=start_time_var, width=20).pack(pady=5)

end_time_var = tk.StringVar()
tk.Label(root, text="End Time (hh:mm:ss):").pack(pady=10)
tk.Entry(root, textvariable=end_time_var, width=20).pack(pady=5)

save_path_var = tk.StringVar()
tk.Label(root, text="Save Path:").pack(pady=10)
tk.Entry(root, textvariable=save_path_var, width=40).pack(pady=5)
tk.Button(root, text="Select Save Directory", command=select_save_directory).pack(pady=5)

tk.Button(root, text="Trim Video", command=start_trimming).pack(pady=20)

root.mainloop()
