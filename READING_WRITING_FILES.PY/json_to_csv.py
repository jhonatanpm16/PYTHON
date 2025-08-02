import json
import csv

json_file_path = 'products.json'
csv_file_path = 'products.csv'

# Leer json
with open(json_file_path, mode='r') as json_file:
    data = json.load(json_file)
    
# Escribir CSV
with open(csv_file_path, mode='w', newline='') as csv_file:
    if data:
        fieldnames = data[0].keys()
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)