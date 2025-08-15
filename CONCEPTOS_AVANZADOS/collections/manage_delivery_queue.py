from collections import deque

def manage_delivery_queue() -> deque:
    # Crea una cola oara gestionar entregas de productos
    delivery_queue = deque(['order1', 'order2', 'order3'])
    delivery_queue.append('order4') # Añade al final de la cola
    delivery_queue.appendleft('order0') # Añade al principio de la cola
    delivery_queue.pop() # Elimina el ultimo elemento
    delivery_queue.popleft() # Elimina el primer elemento
    return delivery_queue

queue = manage_delivery_queue()
print(queue)