# Importation des bibliothèques nécessaires
import requests
import time
import csv
import sys
import os
from datetime import datetime
import json
from login_ing import get_login

# Récupération des headers d'authentification (API Key et Bearer Token)
headers = get_login()
if headers is None:
    input("Problème de login. Vérifiez vos identifiants dans config.data.")
    sys.exit()
# Version de configuration à utiliser (identifiant interne)
version_set_cfg = "28"

# Préparation des headers pour l'envoi de données en JSON
headers_update = headers.copy()  # Utilisation d'une copie pour ne pas altérer les headers originaux
headers_update.update({'Content-Type': 'application/json'})
# Ouverture du fichier CSV contenant les configurations à insérer
# Le fichier contient les relations entre les produits (issus de MAIN_PRICE via ART_ID) 
# et les options (SET_ID de OPT_PRICE)
with open('set_cfg_to_insert.csv', 'r', encoding='utf-8-sig', newline='') as file:
    reader = csv.reader(file)
    for row in reader:
        # On ignore la ligne d'en-tête
        if row[0] != "VERSION":
            # Extraction des informations du produit et de l'option
            artid_op_to_search = row[1] # Exemple: "03PBRA444 090 04"
            setid_op_to_search = row[2] # Exemple: "03ZBRA444UU13 4G"
            
            # Formatage de l'ART_ID pour l'URL (remplacement des espaces par des +)
            artid_op_formatted = artid_op_to_search.replace(" ", "+")
            # Recherche si la configuration existe déjà pour ce produit
            url_search = f"https://api.imprimerie-europeenne.com/v1/workshop/online-printer-setcfg?page=1&limit=1500&order=SET_ID&search={artid_op_formatted}&version={version_set_cfg}"
            try:
                response_set_cfg = requests.get(url_search, headers=headers_update)
            except requests.exceptions.RequestException as e:
                print(f"Erreur de connexion lors de la récupération des infos de SET_CFG : {e}")
                input("Appuyez sur Entrée pour fermer la console...")
                sys.exit()

            if response_set_cfg.status_code != 200:
                print(f"Impossible de récupérer les infos de SET_CFG pour {artid_op_to_search}.")
                continue # On passe au produit suivant en cas d'erreur API

            # Analyse de la réponse de l'API
            data_response = response_set_cfg.json()
            if "data" in data_response and len(data_response["data"]) > 0:
                # On vérifie si l'option (SET_ID) est déjà liée au produit (ART_ID / MAIN_PRICE)
                list_set_id = [line["SET_ID"] for line in data_response["data"]]
                
                if setid_op_to_search not in list_set_id:
                    # Si le lien n'existe pas, on prépare les données pour l'insertion dans SET_CFG
                    json_set_cfg = {
                        "VERSION": version_set_cfg,
                        "ART_ID": row[1],
                        "SET_ID": row[2],
                        "SET_ROOT": row[3],
                        "SYS_ART": row[4],
                        "FACTOR": row[5],
                        "FIX_FACTOR": row[6],
                        "SET_VAT": row[7],
                        "SORTORDER": row[8]
                    }
                    # Envoi de la requête POST pour créer le lien produit-option
                    json_str = json.dumps(json_set_cfg)
                    url_insert_set_cfg = "https://api.imprimerie-europeenne.com/v1/workshop/online-printer-setcfg"
                    response_post_set_cfg = requests.post(url_insert_set_cfg, headers=headers_update, data=json_str)
                    
                    if response_post_set_cfg.status_code == 201:
                        print(f"Lien créé avec succès : {artid_op_to_search} -> {setid_op_to_search}")
                    else:
                        print(f"Échec de l'insertion pour {artid_op_to_search} (Status: {response_post_set_cfg.status_code})")
            else:
                # Si aucune donnée n'est trouvée pour cet ART_ID, on tente un insert direct 
                # (Note : l'URL ici est différente dans le code original - pointant vers opt-price)
                url_insert_set_cfg = "https://api.imprimerie-europeenne.com/v1/workshop/online-printer-art-opt-price"
                
                json_set_cfg = {
                    "VERSION": version_set_cfg,
                    "ART_ID": row[1],
                    "SET_ID": row[2],
                    "SET_ROOT": row[3],
                    "SYS_ART": row[4],
                    "FACTOR": row[5],
                    "FIX_FACTOR": row[6],
                    "SET_VAT": row[7],
                    "SORTORDER": row[8]
                }
                
                json_str = json.dumps(json_set_cfg)
                response_post_set_cfg = requests.post(url_insert_set_cfg, headers=headers_update, data=json_str)
                
                if response_post_set_cfg.status_code == 201:
                    print(f"Insertion initiale ok : {artid_op_to_search} -> {setid_op_to_search}")

# Fin du script
input("Traitement terminé. Appuyez sur Entrée pour fermer...")



