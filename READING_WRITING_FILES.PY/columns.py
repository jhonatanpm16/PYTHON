import csv

file_path = 'products.csv'
updated_file_path = 'products_updated.csv'

with open(file_path, mode='r') as file:
    csv_reader = csv.DictReader(file)

    # Añadimos nuevas columnas
    fieldnames = csv_reader.fieldnames + ['total_value', 'discount']

    with open(updated_file_path, mode='w', newline='') as updated_file:
        csv_writer = csv.DictWriter(updated_file, fieldnames=fieldnames)
        csv_writer.writeheader()

        for row in csv_reader:
            try:
                price = float(row['price'])
                quantity = int(row['quantity'])

                total_value = price * quantity
                discount = price * (1 - 0.10) * quantity  # 10% de descuento

                row['total_value'] = round(total_value, 2)
                row['discount'] = round(discount, 2)

                csv_writer.writerow(row)

            except ValueError:
                print(f"Error de conversión en fila: {row}")
