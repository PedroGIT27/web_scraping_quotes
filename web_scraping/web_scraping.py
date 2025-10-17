import requests
import pandas as pd
from bs4 import BeautifulSoup
import csv
import json

url = "http://quotes.toscrape.com/page/{page}"

data=[]


try:
    #Ponemos un límite de páginas.
    for page in range(1,6):
        # Llamamos a la página web, la formateamos para que lea la página en la que se encuentra el bucle.
        response = requests.get(url.format(page=page))

        if response.status_code==200:
            #Lanzamos excepcion en caso de error.
            response.raise_for_status()
            #Extraer los datos
            #Parseamos el html, creando un objeto BeautifulSoup
            soup=BeautifulSoup(response.text,"html.parser")
            
            quotes=soup.find_all('span',class_='text')
            
            print("Exito")
            
            for quote in quotes:
                print(quote.text.strip())
                
                #Introducimos cada una de las quotes de la pagina web en el array.
                data.append({'quote': quote.text.strip()})

#Lo guardamos en CSV.IMPORTANTE: El encodng debe ser utf-8-sig utf-8 no detecta bien las comillas.
    with open('quotes.csv','w',newline='',encoding='utf-8-sig') as file:
        writer=csv.DictWriter(file,fieldnames=['quote'])
        writer.writeheader()
        writer.writerows(data)
    print('Datos guardados en quotes.csv')

    with open('quotes.json','w',encoding='utf-8') as jsonFile:
        json.dump(data,jsonFile,ensure_ascii=False,indent=4)

    
    
    
    print('Files saved in quotes.json')


    df = pd.DataFrame(data)
    print("Total de frases:", len(df))
    print("Longitud media:", df['quote'].str.len().mean())

              


    
    #print(response.headers)
except requests.RequestException as e:
    print(f"Error al conectar con {url}: {e}")
    exit()
