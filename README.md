

# 🦋 Flying Bugs – Simulation et Catalogue de Créatures Volantes

## 🌌 Introduction
Ce projet est un essai de **modélisation de la croissance de créatures volantes en 2D**.  
Il combine trois dimensions essentielles :
- **Arbre de croissance canonique** : toutes les formes possibles générées par des règles morphologiques strictes.  
- **Simulation énergétique** : vol, consommation, mutations, survie.  
- **Visualisation et traçabilité** : graphes animés, export CSV, rendu graphique.  



## ⚙️ Installation

### Prérequis
- **Python 3.10+**
- Bibliothèques Python :

  pip install matplotlib networkx numpy

- **Graphviz** (pour un rendu hiérarchique des arbres) :

  # macOS
  brew install graphviz

  # Linux (Debian/Ubuntu)
  sudo apt-get install graphviz

  # Windows (choco)
  choco install graphviz


- **ImageMagick** (pour assembler les PNG en grille) :

  # macOS
  brew install imagemagick
  

- **FFmpeg** ( animations en vidéo) :

  # macOS
  brew install ffmpeg
  

---

## 📂 Organisation du projet

```
TP_FlyingBugs/
├── src/
│   ├── build_body_chain.py        # Génère l’arbre canonique et exporte les états en GraphML
│   ├── render_creatures.py        # Rend chaque créature en PNG
│   ├── render_catalogue.py        # Assemble les PNG en une grille
│   ├── animate_root.py            # Anime la créature racine
│   └── simulation/
│       ├── simulate_single_butterfly.py  # Simulation simple d’une créature
│       └── step5_logger.py               # Simulation multi-créatures avec logs CSV
├── catalogue_graphes/             # Export GraphML + PNG des créatures
├── tree_output/                   # Rendus graphiques et vidéos
└── README.md                      # Page d’accueil du projet
```

---

## 🚀 Exécution

Pour lancer tout le pipeline en une seule commande :


python3 src/build_body_chain.py && \
python3 src/render_creatures.py && \
python3 src/render_catalogue.py && \
python3 src/animate_root.py && \
python3 src/simulation/simulate_single_butterfly.py && \
python3 src/simulation/step5_logger.py
```

 Résultats :
- `catalogue_graphes/` → fichiers `.graphml` et `.png` des créatures.  
- `tree_output/body_chain_tree.png` → arbre canonique complet.  
- `tree_output/catalogue_all.png` → grille des créatures.  
- `tree_output/creature_root.mp4` → animation de la racine.  
- `tree_output/simulation_logger.mp4` → simulation multi-créatures.  
- `simulation_log_YYYYMMDD_HHMMSS.csv` → log détaillé des mutations et événements.  

---

## 🧬 Règles de croissance

- Chaque rouge peut recevoir **jusqu’à 6 bleues**.  
- Si un rouge a déjà 6 bleues, il ne peut évoluer qu’en ajoutant un nouveau rouge.  
- La croissance s’arrête à **4 rouges maximum**.  
- L’arbre génère ainsi un **catalogue exhaustif** de créatures possibles.  

---

## 🔋 Modèle énergétique

- **Énergie initiale** : 10 points.  
- **Coût d’un battement d’ailes** :  
  - Base = 0.3  
  - +0.2 par rouge  
  - Réduction par les bleues (par paires) : -0.1 par paire.  
- **Montée verticale** : +0.5 × longueur de la créature par battement.  
- **Cycle de vie** :  
  - Énergie = 0 → mort et chute.  
  - Hauteur ≥ 15 → gain de +10 énergie, téléportation au sol, mutation.  

---

## 📊 Logs et analyse

Chaque événement est tracé dans un CSV :
- Temps  
- Identifiant de la créature  
- Type d’événement (flap, mutation, mort, récompense…)  
- Énergie restante  
- Nombre de rouges et bleues  

 Ces logs permettent d’analyser les stratégies de survie :  
- Faut-il accumuler des rouges pour monter vite ?  
- Ou maximiser les bleues pour économiser l’énergie ?  

---

## 🎭 Le vol des créatures

un petit monde en deux dimensions.  
Au sol, des créatures étranges naissent : un rouge, deux bleues, prêtes à s’envoler.  

À chaque battement d’ailes, elles s’élèvent… mais consomment leur énergie vitale.  
Certaines meurent, d’autres réussissent à atteindre la hauteur où trouver de la nourriture.
Alors, elles regagnent de l’énergie, et mutent : une nouvelle bleue ou un nouveau rouge apparaît.  

Peu à peu, l’arbre de la vie se déploie.  
Les créatures deviennent plus complexes, oscillant entre deux stratégies :  
- **Accumuler des rouges** → corps plus long, montée rapide, mais consommation élevée.  
- **Maximiser les bleues** → ailes efficaces, coût réduit, mais croissance plus lente.  

À l’écran, c’est un ballet étrange :  
- Les rouges forment la colonne vertébrale.  
- Les bleues battent comme des ailes.  
- Les compteurs d’énergie s’affichent, le temps s’écoule, les mutations s’enchaînent.  

Certaines survivent, d’autres s’éteignent.  
Toutes recherchent l'équilibre  entre **énergie, croissance et hasard**.  


