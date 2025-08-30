# Speech Processing Assignment - 1

Justin Benito B
3122223002702
ECE B
4th year

## 📋 Assignment - 1

This notebook contains implementations for 10 different speech processing tasks:

1. **Basic Speech Analysis** - Record name, plot waveform, pitch period estimation, voiced/unvoiced classification
2. **Feature Extraction** - Short-time energy, zero crossing rate, autocorrelation for family names and school
3. **Spectral Analysis** - STFT analysis with different windows (rectangular vs Hamming)
4. **Sampling Rate Effects** - Analysis of audio playback at different sampling rates
5. **Pitch Estimation** - SIFT (Simplified Inverse Filtering Technique)
6. **Cepstral Analysis** - Cepstrum-based pitch estimation and comparison
7. **Spectral Comparison** - STFT vs LPC vs Cepstrum magnitude spectra
8. **LPC Analysis** - Linear Predictive Coding with different orders
9. **Signal Generation** - Monotone signal generation and analysis
10. **Prosodic Analysis** - Spectrogram and pitch contour analysis with emotion

## 🚀 Epdi pannanum na

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download this repository**

   ```bash
   cd path/to/speech-processing-assignment
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**

   **On macOS/Linux:**

   ```bash
   source .venv/bin/activate
   ```

   **On Windows:**

   ```bash
   .venv\Scripts\activate
   ```

4. **Install required packages**

   ```bash
   pip install -r requirements.txt
   ```

5. **Start Jupyter Notebook**

   ```bash
   jupyter notebook
   ```

6. **Open the assignment notebook**
   - Navigate to `assignment.ipynb` in the Jupyter interface
   - Click to open the notebook

## 📁 Project Structure

```
Speech-Processing-Assignment/
│
├── assignment.ipynb          # Main assignment notebook
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── assignment_audios/        # Audio files directory
│   ├── name.wav             # Name recording
│   ├── dad.wav              # Father's name
│   ├── mom.wav              # Mother's name
│   ├── chennai.wav          # School/location name
│   ├── a.wav                # Vowel /a/ recording
│   ├── u.wav                # Vowel /u/ recording
│   ├── ch.wav               # Consonant recording
│   ├── nap.wav              # Nasal-plosive word
│   ├── db.wav               # Voiced segment
│   ├── I_find.wav           # Statement recording
│   └── I_find_emotion.wav   # Emotional recording
│
└── Generated Files/          # Auto-generated during execution
    ├── *.wav               # Synthesized audio files
    └── analysis_results/   # Analysis outputs
```

## 🎵 Audio Setup Instructions

### Option 1: Use Provided Audio Files

If you have the `assignment_audios` folder with pre-recorded files, you can use them directly.

### Audio Requirements

- **Sampling Rate**: 16kHz
- **Channels**: Mono (single channel)
- **Format**: WAV files
- **Content**: Clear speech recordings as specified in each task

Note: wavesurfer la panna takkunu mudicharlaam :)

## 🔧 Configuration

### Changing Audio Directory

To use a different audio folder, update the audio path variables throughout the notebook:

## 📝 Requirements Details

The `requirements.txt` includes:

- **numpy**: Numerical computations
- **matplotlib**: Plotting and visualization
- **librosa**: Audio and music analysis
- **scipy**: Scientific computing (signal processing)
- **sounddevice**: Audio recording and playback
- **soundfile**: Audio file I/O
- **IPython**: Interactive Python features
- **jupyter**: Notebook environment

using this ?
better thanks me later with a samosa okay!!!!
