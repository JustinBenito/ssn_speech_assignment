import os
import glob
from pydub import AudioSegment

def convert_mp3_to_wav():
    """
    Convert all MP3 files in the audios folder to WAV format with:
    - 16kHz sampling rate
    - Mono channel
    - Save to assignment_audios directory
    """
    
    # Source and destination directories
    source_dir = "audios"
    dest_dir = "assignment_audios"
    
    # Create destination directory if it doesn't exist
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        print(f"Created directory: {dest_dir}")
    
    # Get all MP3 files in the audios folder
    mp3_files = glob.glob(os.path.join(source_dir, "*.mp3"))
    
    if not mp3_files:
        print("No MP3 files found in the audios folder.")
        return
    
    print(f"Found {len(mp3_files)} MP3 files to convert:")
    
    # Convert each MP3 file
    for mp3_file in mp3_files:
        try:
            # Get filename without extension
            filename = os.path.basename(mp3_file)
            name_without_ext = os.path.splitext(filename)[0]
            
            # Output WAV file path
            wav_file = os.path.join(dest_dir, f"{name_without_ext}.wav")
            
            print(f"Converting: {filename} -> {name_without_ext}.wav")
            
            # Load MP3 file
            audio = AudioSegment.from_mp3(mp3_file)
            
            # Convert to mono and set sample rate to 16kHz
            audio = audio.set_channels(1)  # Mono
            audio = audio.set_frame_rate(16000)  # 16kHz
            
            # Export as WAV
            audio.export(wav_file, format="wav")
            
            print(f"✓ Successfully converted: {filename}")
            
        except Exception as e:
            print(f"✗ Error converting {filename}: {str(e)}")
    
    print(f"\nConversion complete! Check the '{dest_dir}' folder for converted WAV files.")

if __name__ == "__main__":
    convert_mp3_to_wav()
