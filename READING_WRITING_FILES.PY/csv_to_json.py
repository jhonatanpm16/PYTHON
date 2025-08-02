import json
import csv

csv_file_path = 'products.csv'
json_file_path = 'products.json'

# Leer CSV y convertir a lista de diccionarios 
with open(csv_file_path, mode='r') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    data = list(csv_reader)

# Escribir commo json    
with open(json_file_path, mode='w') as json_file:
        json.dump(data, json_file, indent=4)