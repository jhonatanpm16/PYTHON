import csv 

file_path = 'products.csv'
updated_file_path = 'products_updated.csv'

with open(file_path, mode='r') as file:
    csv_reader = csv.DictReader(file)
    # Obtener los nombres de la columnas existentes
    fieldnames = csv_reader.fieldnames + ['total_value']
    
    
    with open(updated_file_path, mode='w', newline='') as updated_file:
        csv_writer = csv.DictWriter(updated_file, fieldnames=fieldnames)
        csv_writer.writeheader() # Escribir los encabezados
        
        for row in csv_reader:
            row['total_value'] = float(row['price']) *  int(row['quantity'])
            csv_writer.writerow(row)
            
            
#Reto Crear mas filas
with open(file_path, mode='r') as file:
    csv_reader = csv.DictReader(file)
    # Obtener los nombres de las columnas existentes
    fieldnames = csv_reader.fieldnames + ['discount']
    
    with open(updated_file_path, mode='w', newline='') as updated_file:
        csv_writer = csv.DictWriter(updated_file, fieldnames=fieldnames)
        csv_writer.writeheader()
        
        for row in csv_reader:
            row['discount'] = float(row['price']) * (1 - (10/100)) * int(row['quantity'])
            csv_writer.writerow(row)