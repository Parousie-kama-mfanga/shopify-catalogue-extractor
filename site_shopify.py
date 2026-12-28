
import csv
import json
from curl_cffi import requests
from Extraction_web import(detecter_valeur_manquants,detecter_doublon,)
from datetime import datetime
#Enregistre la date et l'heure exactes de l'extraction 
date_extraction=datetime.now().strftime("%d /%m/%Y /%H:%M:%S")
#Recuperation des donnees via L'api json standard de shopify
try:
  #  params={"limit":10}

    url="https://allbirds.com/products.json"
    # Utilisation de curl_cffi (impersonate="chrome") pour simules un vrais navigateur
    reponse=requests.get(url,impersonate="chrome",timeout=10)
    reponse.raise_for_status()
    data=reponse.json()     
except requests.exceptions.RequestException as rr:
    print("oups:",rr)
    data={}
liste=[]
#parcours de chaque produit du catalogue json
for i in data.get("products",[]):
    # Extraction et nettoyage des informations generales du produit
    titre=i.get("title","").strip() or None
    type_produit=i.get("product_type","").strip() or "Non categoriser"
    vendeur=i.get("vendor","").strip() or None
    lien=i.get("handle","").strip() or None
    lien_complet=f"https://allbirds.com/products/{lien}" if lien else None
#parcours des differentes variantes (tailles/modeles) associees au produit    

    for x in i.get("variants",[]):
        #Extraction et conversion du prix actuel au centime pres
        prix=x.get("price","").strip() or None
        convertion=float(prix) if prix else None
        disponibiliter=x.get("available",None)
        ancien_prix=x.get("compare_at_price")
        ancien_prix=float(ancien_prix) if ancien_prix else None
        if ancien_prix and convertion and ancien_prix > convertion:
             reduction=round((ancien_prix-convertion)/ancien_prix * 100)
             reduction=f"-{reduction}%"
        else:
            reduction="0%"
        taille=x.get("title","").strip() or None   
        catalogue={"TITRE":titre,"TAILLE":taille,"TYPE DE PRODUITS":type_produit,"NOM DU VENDEUR":vendeur,"LIEN":lien_complet
            ,"PRIX":convertion,"DISPONIBILITER":disponibiliter,"ANCIEN PRIX":ancien_prix,
             "REDUCTION":reduction,"DATE/HEUR":date_extraction }
        champs=["TITRE","TAILLE","TYPE DE PRODUITS","NOM DU VENDEUR","LIEN","PRIX","DISPONIBILITER"
                    ,"ANCIEN PRIX","REDUCTION","DATE/HEUR"]
        liste.append(catalogue)

#controle des qualiter des donnees
doublon=detecter_doublon(liste,champs)
valeur_absent=detecter_valeur_manquants(liste,champs)
print("VALEURS ABSENT:",valeur_absent)
print("DOUBLON:",doublon)

#Exportation en csv et json
with open("site_shopify.csv","w",encoding="utf-8-sig",newline="") as file:
    donner=csv.DictWriter(file,fieldnames=champs,delimiter=";")
    donner.writeheader()
    donner.writerows(liste)
with open("site_shopify.json","w",encoding="utf-8") as fichier:
    json.dump(liste,fichier,indent=4,ensure_ascii=False)    
