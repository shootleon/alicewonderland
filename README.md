# BOOKWORM

**Projet EPITECH – Moteur NLP sur les livres du Project Gutenberg**

---

## Répartition

- Hector : entities + summarize + similar + card + CLI
- Rayan : fetch + clean + lexdiv + topics + load

---

## Description

Bookworm est un outil en ligne de commande qui analyse des livres du Project Gutenberg. Il permet d'extraire des informations utiles comme les personnages, les lieux, un résumé, ou encore des livres similaires.

---

## Commandes disponibles

- **--lexdiv** → métriques de diversité lexicale du livre
- **--topics** → principaux thèmes du livre par section
- **--entities** → personnages et lieux détectés dans le livre
- **--summarize** → résumé du livre en quelques phrases
- **--similar** → 5 livres les plus proches triés par similarité
- **--card** → fiche complète qui regroupe toutes les infos

---

## Installation

Créer un environnement virtuel, installer les dépendances avec pip, télécharger le modèle spacy anglais et les données nltk. Tout est listé dans le requirements.txt.