import os
import subprocess

def time_to_seconds(time_str):
    """Converts a time string in the format hh:mm:ss to seconds."""
    h, m, s = map(int, time_str.split(':'))
    return h * 3600 + m * 60 + s

def get_trimmed_filename(original_filename, duration, save_path, count=0):
    # Extract file name without extension and the file extension
    base_name, extension = os.path.splitext(os.path.basename(original_filename))
    
    # If count is greater than 0, append it to the filename
    suffix = f"_{count}" if count > 0 else ""
    
    # Return the new filename with the save path
    return os.path.join(save_path, f"{base_name}-{duration}s{suffix}{extension}")

def trim_video(original_path, start_time, end_time, save_path):
    # Calculate trimmed video duration
    duration = end_time - start_time
    
    # Generate trimmed video filename
    count = 0
    new_filename = get_trimmed_filename(original_path, duration, save_path, count)
    while os.path.exists(new_filename):
        count += 1
        new_filename = get_trimmed_filename(original_path, duration, save_path, count)
    
    # Use ffmpeg to trim the video
    cmd = [
        "ffmpeg",
        "-i", original_path,
        "-ss", str(start_time),
        "-to", str(end_time),
        "-c:v", "libx264",  # Encode video stream with x264 codec
        "-c:a", "aac",     # Encode audio stream with AAC codec
        "-crf", "23",      # Set quality, lower values mean higher quality. Default is 23
        "-preset", "veryfast",  # Choose encoding speed/quality trade-off
        new_filename
    ]
    
    subprocess.run(cmd)
    
    print(f"Trimmed video saved as: {new_filename}")

if __name__ == "__main__":
    video_path = input("Enter the path to the video: ")
    
    try:
        start_time_str = input("Enter the start time (hh:mm:ss): ")
        start_time = time_to_seconds(start_time_str)
        
        end_time_str = input("Enter the end time (hh:mm:ss): ")
        end_time = time_to_seconds(end_time_str)

        save_path = input("Enter the location where you want the video saved or cloned: ")

        # Create the directory if it doesn't exist
        if not os.path.exists(save_path):
            os.makedirs(save_path)

        if os.path.exists(video_path) and start_time < end_time:
            trim_video(video_path, start_time, end_time, save_path)
        else:
            print("Invalid inputs!")
    except ValueError:
        print("Invalid time format. Please ensure it's in the hh:mm:ss format.")
