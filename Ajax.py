import requests
import csv
import json

from Extraction_web import(detecter_valeur_manquants,detecter_doublon,detecter_negatifs,
detecter_non_numerique)
from datetime import datetime 
date_extraction=datetime.now().strftime("%d /%m /%Y/ %H:%M:%S")

annee=[2015,2014,2013,2012,2011,2010]
liste=[]

for i in annee:
    tentative=0
    while tentative <3:
      headers={"user-Agent":"Mozilla/5.0"}
      url=f"https://www.scrapethissite.com/pages/ajax-javascript/?ajax=true&year={i}"
      tentative +=1
    extraire=requests.get(url,headers=headers)
    print(tentative)

    extraire.raise_for_status()
    reponse=extraire.json()        
    for x in reponse:
         titre=x.get("title",None).strip()
         annee=x.get("year",None)
         annee=int(annee)
         nominations=x.get("nominations",None)
         nominations=int(nominations)
         oscars_gagnes=x.get("awards",None)
         oscars_gagnes=int(oscars_gagnes)
         data={"TITRE":titre,"ANNEE":annee,"NOMINATION":nominations,"OSCARS-GAGNES":oscars_gagnes,"DATE":date_extraction}
         liste.append(data)
         champs=["TITRE","ANNEE","NOMINATION","OSCARS-GAGNES","DATE"]
valeur_absent=detecter_valeur_manquants(liste,champs) 
doublon=detecter_doublon(liste,champs)
valeur_negative=detecter_negatifs(liste,nominations)
print("VALEUR MANQUANT:",valeur_absent) 
print("DOUBLON:",doublon)
print("DETECTER VALEURS NEGATIVE:",valeur_negative)

with open("Ajax.csv","w",encoding="utf-8-sig",newline="") as file:
    element_csv=csv.DictWriter(file,fieldnames=champs,delimiter=";")
    element_csv.writeheader()
    element_csv.writerows(liste)
with open("Ajax.json","w",encoding="utf-8")as fichier:
    json.dump(liste,fichier,indent=4)    

      


   