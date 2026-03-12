from main import*

while True:
    mostrar_menu()
    try:
        opcion = int(input("Seleccione una opción: "))  
    except ValueError:
        print("Por favor, ingrese un número válido.")
        continue    
    if opcion == 1:
        agregar_producto()
    elif opcion == 2:
        listar_productos()
    elif opcion == 3:
        actualizar_producto()
    elif opcion == 4:
        eliminar_producto()
    elif opcion == 5:
        calcular_total_inventario()
    elif opcion == 6:
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")
        