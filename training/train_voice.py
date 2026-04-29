"""
training/train_voice.py — Phase 16
Train a custom JARVIS voice using Coqui XTTS v2.
Requires: 5+ minutes of reference audio samples.
Install: pip install TTS
"""

import os
from pathlib import Path

SAMPLES_DIR = Path("./voice_samples")
OUTPUT_DIR = Path("./voice_model")


def check_samples():
    SAMPLES_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)
    wavs = list(SAMPLES_DIR.glob("*.wav")) + list(SAMPLES_DIR.glob("*.mp3"))
    if not wavs:
        print(f"No voice samples found in {SAMPLES_DIR}")
        print("Add at least 5 minutes of your voice (WAV/MP3 files) to the directory.")
        print("Record yourself speaking naturally — reading, talking, explaining.")
        return False

    # Rough WAV duration estimate for quick feedback.
    total_secs = sum(os.path.getsize(w) / (16000 * 2) for w in wavs if w.suffix == ".wav")
    if total_secs > 0:
        print(f"Estimated WAV duration: {total_secs / 60:.1f} minutes")
    print(f"Found {len(wavs)} samples.")
    return True


def clone_voice_xtts(reference_audio: str, text: str, output_path: str = "cloned_output.wav"):
    """
    Generate speech using XTTS v2 voice cloning.
    reference_audio: path to a WAV file of the target voice (6-30 seconds).
    """
    try:
        from TTS.api import TTS

        tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")
        tts.tts_to_file(
            text=text,
            speaker_wav=reference_audio,
            language="en",
            file_path=output_path,
        )
        print(f"Cloned voice saved: {output_path}")
        return output_path
    except ImportError:
        print("Install Coqui TTS: pip install TTS")
        return None
    except Exception as e:
        print(f"Voice clone error: {e}")
        return None


def integrate_with_jarvis():
    """
    After generating voice samples, update JARVIS TTS to use cloned voice.
    Adds 'cloned' voice option to VOICE_PROFILES.
    """
    instructions = """
    To use cloned voice in JARVIS:
    1. Add WAV samples to ./voice_samples/
    2. Run: python training/train_voice.py
    3. In jarvis.py, add to VOICE_PROFILES:
       "cloned": "cloned"  # Special key handled below
    4. In the speak() function, add:
       if voice == "cloned":
           from training.train_voice import clone_voice_xtts
           # Use XTTS for generation instead of edge_tts
    """
    print(instructions)


if __name__ == "__main__":
    if check_samples():
        wavs = list(SAMPLES_DIR.glob("*.wav"))
        if wavs:
            print(f"Testing with: {wavs[0]}")
            clone_voice_xtts(
                reference_audio=str(wavs[0]),
                text="Hello, I am JARVIS, your personal AI assistant.",
                output_path="test_cloned_voice.wav",
            )
            print("Test complete. Play test_cloned_voice.wav to check quality.")
    integrate_with_jarvis()
