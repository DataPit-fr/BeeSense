# 🐝 BeeSense – Surveillance intelligente des pollinisateurs pour l’agriculture

## 🌱 Concept

**BeeSense** est un système embarqué innovant qui utilise **l’intelligence artificielle** et des **capteurs miniaturisés** pour surveiller en temps réel l’activité des pollinisateurs (abeilles, bourdons, papillons, etc.).  
L’objectif est double :
- **Optimiser la pollinisation des cultures** en donnant aux agriculteurs des données exploitables.  
- **Contribuer à la protection des pollinisateurs** en détectant des comportements anormaux ou signes de stress (pesticides, climat, maladies).

---

## 🚀 Objectifs

- Développer un **dispositif embarqué basse consommation** capable d’identifier les pollinisateurs par vision et acoustique.  
- Fournir des **indicateurs en temps réel** : nombre de visites, espèces dominantes, durée des interactions avec les fleurs.  
- Créer une **interface web/mobile** simple pour visualiser les données.  
- Détecter et alerter en cas de **baisse inhabituelle de l’activité pollinisatrice**.  

---

## 🛠️ Architecture du système

### Composants matériels
- 🎥 **Caméra embarquée** (vision par ordinateur pour reconnaissance d’espèces).  
- 🎤 **Micro-capteur acoustique** (analyse du son des battements d’ailes).  
- 🌡️ **Capteurs environnementaux** (température, humidité, luminosité).  
- 💻 **Microcontrôleur / Raspberry Pi Zero 2 W** pour traitement local et transmission.  

### Composants logiciels
- 🔹 **YOLOv8 / MobileNetV2** pour détection et classification des pollinisateurs.  
- 🔹 **Algorithmes de traitement audio** pour reconnaissance acoustique.  
- 🔹 **Pipeline Edge ML** pour inférence en temps réel.  
- 🔹 **API REST** pour transmission des données vers le cloud.  
- 🔹 **Dashboard web/mobile (React/Next.js)** pour la visualisation.  

---

## 📊 Données collectées

- Compte de visites de pollinisateurs par espèce.  
- Distribution temporelle (activité selon l’heure de la journée).  
- Indicateurs de stress : ralentissement de l’activité, sons anormaux.  
- Conditions environnementales corrélées.  

---

## 📦 Organisation du dépôt











---

## ⚙️ Technologies utilisées

- **Embarqué** : Raspberry Pi 5, caméras IR, capteurs environnementaux (température, humidité, CO₂).  
- **IA/ML** : PyTorch, TensorFlow Lite, YOLOv8 pour détection temps réel.  
- **Data Processing** : NumPy, SciPy, librosa (analyse audio), OpenCV.  
- **Cloud** : AWS IoT Core / S3, GCP Pub/Sub (au choix).  
- **Frontend** : Next.js + Tailwind pour le dashboard.  
- **Orchestration** : Docker, Kubernetes (optionnel).  

---

## 🔬 Cas d’usage

- 👩‍🌾 **Agriculteurs** : suivre la santé des pollinisateurs et adapter les pratiques.  
- 🌍 **Écologues** : mesurer l’impact environnemental sur la biodiversité.  
- 🏭 **Industrie agroalimentaire** : optimiser la productivité des cultures.  

---

## 📈 Roadmap

- [ ] Définition du protocole expérimental (type de ruches, capteurs).  
- [ ] Collecte initiale de données (audio + vidéo).  
- [ ] Développement du pipeline IA (détection et classification).  
- [ ] Déploiement edge sur Raspberry Pi.  
- [ ] Création du dashboard cloud.  
- [ ] Tests pilotes avec exploitations agricoles partenaires.  

---

## 🤝 Contribution

Les contributions sont les bienvenues !  
👉 Voir [CONTRIBUTING.md](CONTRIBUTING.md) pour les règles et bonnes pratiques.

---

## 📜 Licence

Ce projet est distribué sous licence **MIT** – voir le fichier [LICENSE](LICENSE).  

---

## 👨‍💻 Auteurs

- **Pierre Hirsch** – Data Scientist & Embedded AI Engineer  
- Contributions externes bienvenues !

