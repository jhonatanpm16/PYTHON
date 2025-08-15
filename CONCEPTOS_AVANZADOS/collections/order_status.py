from enum import Enum

class OrderStatus(Enum):
    PENDING = 1 # Pendiente
    SHIPPED = 2 # Enviado
    DELIVERED = 3 # Entregado
    
def check_order_status(status: OrderStatus):
    # Comprueba el esado del pedido y devuelve un mensaje
    if status == OrderStatus.PENDING:
        return 'Order is still pending'
    elif status == OrderStatus.SHIPPED:
        return 'Order has been shipped'
    elif status == OrderStatus.DELIVERED:
        return 'Order has been delivered'
    else:
        return 'Unknown order status'
    
print(check_order_status(OrderStatus.DELIVERED))