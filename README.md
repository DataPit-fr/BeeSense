# BeeSense — Monitoring intelligent des ruches

BeeSense collecte des données environnementales et audio/vidéo des ruches, détecte événements (essaimage, varroa, faible activité) et fournit un dashboard web/mobile pour le suivi et les alertes.

## Composants
- `src/sensors` : scripts d'acquisition (capteurs, micro, caméra) + simulateur
- `src/edge` : traitement local (Raspberry Pi) et déploiement TFLite
- `src/ml` : prétraitement audio, génération de spectrogrammes, dataset, entraînement et export
- `src/api` : API FastAPI pour ingestion, inférence et gestion des ruches
- `src/mobile` : client Flutter minimal pour visualisation & alertes
- `configs`, `docs`, `scripts`, `notebooks`, `tests`, `docker`

## Démarrage rapide (local)
```bash
# simuler des capteurs
python scripts/run_simulator.py --n 20

# lancer l'API (dev)
cd src/api && uvicorn app:app --reload --port 8000
```

_Mis à jour: 2025-08-16_
