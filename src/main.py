import os
from analyzer import analyze_track

def main():
    print("--- Audio Key & BPM Tool (Running on pip 26.1) ---")
    
    # Looks for the 'data' folder we created earlier
    data_folder = os.path.join("..", "data")
    
    # List all files in the data folder
    files = [f for f in os.listdir(data_folder) if f.endswith(('.mp3', '.wav', '.flac'))]
    
    if not files:
        print("No audio files found in the /data folder!")
        return

    for file_name in files:
        path = os.path.join(data_folder, file_name)
        print(f"Analyzing: {file_name}...")
        
        try:
            bpm, key = analyze_track(path)
            print(f" >> Result: {bpm} BPM | {key}")
            print("-" * 30)
        except Exception as e:
            print(f" >> Error processing {file_name}: {e}")

if __name__ == "__main__":
    main()