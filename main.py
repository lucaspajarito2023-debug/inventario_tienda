inventario = []
def mostrar_separador():
    print("=" * 50)

def mostrar_menu():
    mostrar_separador()
    print("  Gestión de Inventario")
    mostrar_separador()
    print("1. Agregar Producto")
    print("2. Listar Productos")
    print("3. Actualizar Producto")
    print("4. Eliminar Producto")
    print("5. Calcular Total del Inventario")
    print("6. Salir")
    mostrar_separador()

def agregar_producto():
    nombre = input("Ingrese el nombre del producto: ").capitalize().strip()
    try:
     precio = float(input("Ingrese el precio del producto: "))
     cantidad = int(input("Ingrese la cantidad del producto: "))
    except ValueError:
        print("Por favor, ingrese valores numéricos válidos.")
        return

    existe = any(p["nombre"].lower() == nombre.lower() for p in inventario)
    if existe:
        print("El producto ya existe en el inventario.")
        return
      
    if  precio < 0 or cantidad < 0:
        print("El precio y la cantidad deben ser valores positivos.")
        return
    
    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }
    inventario.append(producto) 
    print("Producto agregado correctamente.")

def listar_productos():
    if not inventario:
        print("No hay productos en el inventario.")
        return
    else:
        print("Productos en el inventario:")
        for idx, producto in enumerate(inventario, start=1):
            print(f"{idx}. {producto['nombre']} - Precio: ${producto['precio']} - Cantidad: {producto['cantidad']}")
 

def actualizar_producto():
    nombre = input("ingrese el nombre del producto a actualizar: ").strip().capitalize()
    if nombre.strip().capitalize() not in (p["nombre"].lower().capitalize() for p in inventario):
        print("El producto no existe en el inventario.")
        return
    else:
        if nombre.lower() in (p["nombre"].lower() for p in inventario):
            try:
                nueva_cantidad = int(input("Ingrese la nueva cantidad del producto: "))
            except ValueError:
                print("Por favor, ingrese valores numéricos válidos.")
                return
            for producto in inventario:
                if producto["nombre"].lower().capitalize() == nombre.lower().capitalize():
                    producto["cantidad"] = nueva_cantidad
                    print("Producto actualizado correctamente.")
                    break
     

def eliminar_producto():
    nombre = input("ingres el nombre del producto a eliminar: ").capitalize().strip()
    if nombre not in (p["nombre"].capitalize().strip() for p in inventario):
        print("El producto no existe en el inventario.")
        return
    else:
        for producto in inventario:
            if producto["nombre"].capitalize().strip() == nombre:
                inventario.remove(producto)
                print("Producto eliminado correctamente.")
                break

def calcular_total_inventario():
    total = sum(p["precio"] * p["cantidad"] for p in inventario)
    print(f"El total del inventario es: ${total:.2f}")  