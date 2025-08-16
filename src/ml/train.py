"""Entraînement placeholder pour BeeSense."""
import yaml, pathlib
def train(cfg_path='configs/default.yaml'):
    cfg = yaml.safe_load(pathlib.Path(cfg_path).read_text())
    print('Lancement entraînement avec', cfg)
    # TODO: charger dataset, créer modèle, entraîner, sauvegarder
if __name__ == '__main__':
    import sys
    cfg = sys.argv[1] if len(sys.argv)>1 else 'configs/default.yaml'
    train(cfg)
