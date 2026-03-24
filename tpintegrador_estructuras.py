#ejercicio 1 - CAJA DEL KIOSCO
cantidad_productos = float("inf")


nombre_cliente = input("Cliente: ")
 

while not nombre_cliente.isalpha():
    print("ingrese un nombre valido")
    nombre_cliente = input("Ingrese su nombre: ")

cantidad_productos = input("Cantidad de productos: ")

while not cantidad_productos.isdigit():
    cantidad_productos = input("Error, ingrese solo numeros: : ")
cantidad_productos = int(cantidad_productos)

for cont in range (cantidad_productos):
    precio = float(input(f"Producto {cont+1}: - Precio: "))
    descuento = input("Descuento (S/N): ").lower()

if descuento == "s":
    precio_con_descuento = precio - (precio * 0.10) 

precio_con_descuento = precio_con_descuento + precio_con_descuento
precio = precio + precio
ahorro = precio - precio_con_descuento
promedio_por_producto = precio_con_descuento / cantidad_productos


print(f"Total sin descuentos: $ {precio}")
print(f"Total con descuento: $ {precio_con_descuento}")
print(f"Ahorro total: $ {ahorro}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")

      
      


    
    
    








