# Bibliothèque d'Analyse Statistique

Cette bibliothèque Python implémente une solution modulaire pour l'analyse statistique en utilisant des patrons de conception classiques.

## Patrons de Conception Utilisés

1.  **Stratégie (Strategy)** : Utilisé pour définir une famille d'algorithmes statistiques (Moyenne, Médiane, Écart-type, Corrélation, Régression). L'interface `MethodeStatistique` permet d'interchanger ces algorithmes dynamiquement dans la classe `Analyseur`.
2.  **Singleton** : Utilisé pour la classe `JournalCalculs`. Cela garantit qu'une seule instance du journal existe dans toute l'application, centralisant ainsi l'historique de tous les calculs effectués.

## Structure du Projet

-   `stats_library/core.py` : Contient l'interface de base et le Singleton du journal.
-   `stats_library/strategies.py` : Contient les implémentations concrètes des calculs et la classe `Analyseur`.
-   `main.py` : Script client démontrant le chargement de données CSV, l'exécution des analyses et la consultation du journal.

## Utilisation

Pour lancer la démonstration :
```bash
python3 main.py
```

## Fonctionnalités
- Chargement de données depuis un fichier CSV.
- Calcul de la Moyenne, Médiane, Écart-type.
- Calcul de la Corrélation entre deux séries.
- **Bonus** : Calcul de la Régression Linéaire.
- Journalisation automatique de chaque opération avec horodatage.
