"""Exemple: lire un fichier audio et retourner samples (placeholder)."""
import soundfile as sf

def read_audio(path):
    data, sr = sf.read(path)
    return data, sr
