"""Pipeline edge minimal: collecte -> preprocess -> inference -> upload (placeholders)."""
import time, pathlib, json

def collect():
    print('Collecte depuis capteurs locaux (placeholder)')

def preprocess():
    print('Prétraitement local (spectrogrammes, etc.)')

def infer():
    print('Inference TFLite (placeholder) — retourne détection fictive')
    return {'swarming': 0.03, 'varroa':0.05, 'normal':0.92}

def upload(res):
    print('Upload vers API:', res)

def run():
    collect()
    preprocess()
    res = infer()
    upload(res)

if __name__ == '__main__':
    run()
