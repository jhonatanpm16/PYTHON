from collections import Counter

def count_sales(sales: list[str]) -> Counter:
    # Usa counter para contar cuantos productos de cada tipo se han vendido
    return Counter(sales)

sales = ['laptop', 'smartphone', 'tablet', 'laptop', 'smartphone']
result = count_sales(sales)
print(result) 