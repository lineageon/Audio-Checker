import os
import sys
from analyzer import analyze_track

def main():
    print("--- Audio Key & BPM Tool (Running on pip 26.1) ---")
    
    
    if len(sys.argv) > 1:
      
        files = sys.argv[1:]
    else:
        
        data_folder = os.path.join("..", "data")
        
        if not os.path.exists(data_folder):
            print("No audio files provided and /data folder not found!")
            return
        
      
        files = [os.path.join(data_folder, f) for f in os.listdir(data_folder) if f.endswith(('.mp3', '.wav', '.flac'))]
        
        if not files:
            print("No audio files found in the /data folder!")
            return

 

    for file_path in files:
    
        file_name = os.path.basename(file_path)
        
   


        if not os.path.exists(file_path):
            print(f" >> Error: File not found - {file_path}")
            continue
        
  
        if not file_path.endswith(('.mp3', '.wav', '.flac')):
            print(f" >> Skipped: {file_name} (not a supported audio format)")
            continue
        
        print(f"Analyzing: {file_name}...")
        
        try:
            bpm, key = analyze_track(file_path)
            print(f" >> Result: {bpm} BPM | {key}")
            print("-" * 30)
        except Exception as e:
            print(f" >> Error processing {file_name}: {e}")
            print("-" * 30)

if __name__ == "__main__":
    main()