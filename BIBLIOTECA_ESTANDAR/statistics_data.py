import statistics
import csv

# Leer los datos de un archivo desde  un archivo csv
monthly_sales = {}
with open('monthly_sales.csv', mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        month = row['month']
        sales = int(row['sales'])
        monthly_sales[month] = sales
        
sales = list(monthly_sales.values())
print(sales)

# Hallar las media
mean_sales = statistics.mean(sales)
print(f'La media es: {mean_sales}')

# Hallar las mediana
median_sales = statistics.median(sales)
print(f'La mediana es: {median_sales}')

# Hallar las moda
mode_sales = statistics.mode(sales)
print(f'La moda es: {mode_sales}')

# Desviacion estandar
stdev = statistics.stdev(sales)
print(f'La desviación estandar es: {stdev}')

# Hallar la varianza
variance_sales = statistics.variance(sales)
print(f'La varianza  es: {variance_sales}')


max_sales = max(sales)
min_sales = min(sales)

range_sales = max_sales - min_sales
print(f'Rango de ventas: {range_sales}')