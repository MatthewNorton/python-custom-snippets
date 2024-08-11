import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Read the list of songs from data/song_list.txt
with open('data/song_list.txt', 'r') as file:
    songs = [line.strip() for line in file.readlines()]

# Function to get BPM from songbpm.com
def get_bpm(song):
    base_url = "https://songbpm.com/"
    response = requests.get(base_url + "search", params={"q": song})
    soup = BeautifulSoup(response.content, 'html.parser')
    
    try:
        bpm = soup.find("span", class_="bpm").text.strip()
        return bpm
    except AttributeError:
        return None

# Get BPM for each song
song_bpm = {song: get_bpm(song) for song in songs}

# Convert to DataFrame
df = pd.DataFrame(list(song_bpm.items()), columns=["Song", "BPM"])

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

# Save DataFrame to a CSV file
output_file = 'output/song_bpm_data.csv'
df.to_csv(output_file, index=False)

# Print DataFrame
print(df)
