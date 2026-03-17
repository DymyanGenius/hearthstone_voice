"""
Run this once to generate sound_index.json
python generate_sound_index.py
"""
import os, json

sound_dir = 'sound_files'
files = [f for f in os.listdir(sound_dir) if f.endswith('.wav')]
files.sort()

with open('sound_index.json', 'w', encoding='utf-8') as fp:
    json.dump(files, fp, ensure_ascii=False)

print(f"Generated sound_index.json with {len(files)} files")
