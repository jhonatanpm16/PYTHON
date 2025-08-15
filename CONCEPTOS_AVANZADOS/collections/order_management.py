from collections import defaultdict
from collections import Counter
from enum import Enum


class order_status(Enum):
    PENDING = 1
    IN_PROGRESS = 2
    SENT = 3
    DELIVERED = 4
    CANCELED = 5
    
class Product:
    LAPTOP = 1000
    MOUSE = 25
    KEYBOARD = 50
    DISPLAY = 200
    
# Diccionaro para agrupar pedidos por su estado
orders_by_state = defaultdict(list)

# Un pedido de ejemplo
order_1 = {
    'id': 'A123',
    'product': Counter([Product.LAPTOP, Product.MOUSE, Product.LAPTOP]),
    'customer': 'Ana',
}

#Añadir el pedido a la colección
orders_by_state[order_status.PENDING].append(order_1)

# Otro pedido de ejemplo
order_2 = {
    'id': 'B234',
    'product': Counter([Product.KEYBOARD, Product.LAPTOP, Product.KEYBOARD]),
    'customer': 'Luis'
}
orders_by_state[order_status.IN_PROGRESS].append(order_2)

# Mover un pedido de estado
orders_by_state[order_status.IN_PROGRESS].append(orders_by_state[order_status.PENDING].pop(0))

# Mostrar el estado actual de los pedidos
print('---Estado de los pedidos---')
for status, order_list in orders_by_state.items():
    print(f'\n{status.name} ({len(order_list)} pedidos)')
    for order in order_list:
        print(f'  -ID: {order['id']}, Customer: {order['customer']}')
        print(f'   Productos: {dict(order['product'])}')
        
# Ejemplo de un calculo rapido con Counter
total_products = sum(orders_by_state[order_status.IN_PROGRESS][0]['product'].values())
print(f'\nTotal de productos en el pedido B456: {total_products}')