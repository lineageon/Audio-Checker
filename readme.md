# Audio Key & BPM Checker 🎵

A local Python tool built to analyze audio tracks for BPM (Beats Per Minute) and Musical Key detection. Perfect for underground artists and producers to quickly tag their beats.

## 🚀 Features
- **Accurate BPM Detection:** Uses Librosa's onset envelope tracking.
- **Key Detection:** Implements Chroma feature analysis to match harmonic content to Major/Minor scales.
- **Batch Processing:** Analyzes all files in the `/data` folder at once.

## 🛠️ Setup
1. Clone this repo.
2. Create a virtual environment: `python -m venv .venv`.
3. Activate it and install dependencies:
   ```bash
   pip install -r requirements.txt