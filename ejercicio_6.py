def descuento(valor_producto,descuento):
    return valor_producto-(valor_producto*descuento) 
print(f"Su precio a pagar con descuento es de: {descuento(120000,0.20)}")

def descuento(valor_producto,descuento):
    return valor_producto-(valor_producto*descuento) 
print(f"Su precio a pagar con descuento es de: {descuento(float(input("Ingrese el valor del producto: ")),float(input("Ingrese el porcentaje de descuento en decimal (ejemplo 0.20 para 20%): ")))}")