# Projet : UPDATE_SET_CFG

Ce script Python permet d'assurer techniquement la liaison entre la base de données des produits (`MAIN_PRICE`) et les grilles de prix d'options (`OPT_PRICE`). Il permet de mettre à jour ou d'insérer des configurations (`SET_CFG`) autorisant le couplage entre un produit spécifique et ses options tarifaires.

## Fonctionnement

Le script réalise les actions suivantes :
1. **Authentification** : Utilise le module `login_ing` pour obtenir un token de connexion à l'API via les identifiants présents dans `config.data`.
2. **Lecture du fichier CSV** : Parcourt le fichier `set_cfg_to_insert.csv` contenant les configurations à traiter.
3. **Vérification de l'existence** : Pour chaque ligne, vérifie via l'API si le couplage produit-option existe déjà.
4. **Mise à jour / Insertion** : 
   - Si le couplage n'existe pas, il l'insère.
   - Si aucune donnée n'est trouvée pour le produit, il réalise une insertion initiale (souvent vers `opt-price`).

## Pré-requis

- Python 3.x
- Bibliothèques listées dans `requirements.txt`
- Fichier `config.data` contenant vos identifiants API :
  ```text
  login=votre_login
  password=votre_mot_de_passe
  your_api_key=votre_cle_api
  ```

## Utilisation

1. Préparez votre fichier `set_cfg_to_insert.csv` avec les colonnes suivantes :
   - `VERSION`, `ART_ID`, `SET_ID`, `SET_ROOT`, `SYS_ART`, `FACTOR`, `FIX_FACTOR`, `SET_VAT`, `SORTORDER`
2. Lancez le script :
   ```bash
   python update_set_cfg.py
   ```

## Auteur
[Votre Nom/Organisation]
