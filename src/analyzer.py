import librosa
import numpy as np

def analyze_track(path):
    # Load the audio (preserves original quality)
    y, sr = librosa.load(path, sr=None)
    
    # 1. Detect BPM
    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    
    # FIX: Add [0] to get the first value from the array
    bpm = round(float(np.atleast_1d(tempo)[0]))
    
    # 2. Detect Key (Chromagram analysis)
    y_harm = librosa.effects.harmonic(y)
    chroma = librosa.feature.chroma_cqt(y=y_harm, sr=sr)
    chroma_sum = np.sum(chroma, axis=1)
    
    keys = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']
    
    # Major/Minor profiles for comparison
    major = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29, 2.88]
    minor = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34, 3.17]
    
    maj_scores = [np.corrcoef(chroma_sum, np.roll(major, i))[0, 1] for i in range(12)]
    min_scores = [np.corrcoef(chroma_sum, np.roll(minor, i))[0, 1] for i in range(12)]
    
    if max(maj_scores) > max(min_scores):
        key = f"{keys[np.argmax(maj_scores)]} Major"
    else:
        key = f"{keys[np.argmax(min_scores)]} Minor"
        
    return bpm, key