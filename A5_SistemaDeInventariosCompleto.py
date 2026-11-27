import os

NOMBRE_ARCHIVO = "productos.txt"

def localizar_archivo():
    carpeta_script = os.path.dirname(os.path.abspath(__file__))
    carpeta_actual = os.getcwd()
    candidatos = [
        os.path.join(carpeta_actual, NOMBRE_ARCHIVO),
        os.path.join(carpeta_script, NOMBRE_ARCHIVO),
        os.path.join(carpeta_actual, NOMBRE_ARCHIVO + ".txt"),
        os.path.join(carpeta_script, NOMBRE_ARCHIVO + ".txt"),
    ]
    for ruta in candidatos:
        if os.path.isfile(ruta):
            return ruta
    return os.path.join(carpeta_script, NOMBRE_ARCHIVO)

RUTA_ARCHIVO = localizar_archivo()

def leer_productos():
    if not os.path.isfile(RUTA_ARCHIVO):
        return []
    productos = []
    with open(RUTA_ARCHIVO, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            linea = linea.strip()
            if linea:
                datos = linea.split(",")
                if len(datos) == 5:
                    try:
                        productos.append({
                            "id": int(datos[0]),
                            "producto": datos[1],
                            "categoria": datos[2],
                            "precio": float(datos[3]),
                            "existencia": int(datos[4])
                        })
                    except ValueError:
                        continue
    return productos

def guardar_productos(productos):
    with open(RUTA_ARCHIVO, "w", encoding="utf-8") as archivo:
        for p in productos:
            archivo.write(f"{p['id']},{p['producto']},{p['categoria']},{p['precio']},{p['existencia']}\n")

def mostrar_producto(p):
    print("-" * 40)
    print(f"ID:         {p['id']}")
    print(f"Producto:   {p['producto']}")
    print(f"Categoría:  {p['categoria']}")
    print(f"Precio:     {p['precio']}")
    print(f"Existencia: {p['existencia']}")
    print("-" * 40)

def obtener_ultimo_id():
    productos = leer_productos()
    if not productos:
        return 0
    return max(p["id"] for p in productos)

def registrar_productos():
    print("\n=== REGISTRAR PRODUCTOS ===")
    if not os.path.isfile(RUTA_ARCHIVO):
        open(RUTA_ARCHIVO, "w", encoding="utf-8").close()
    while True:
        nuevo_id = obtener_ultimo_id() + 1
        producto = input("Nombre del producto: ").strip()
        categoria = input("Categoría: ").strip()
        try:
            precio = float(input("Precio: "))
            existencia = int(input("Existencia: "))
        except ValueError:
            print("Precio o existencia inválidos. Producto no registrado.")
        else:
            with open(RUTA_ARCHIVO, "a", encoding="utf-8") as archivo:
                archivo.write(f"{nuevo_id},{producto},{categoria},{precio},{existencia}\n")
            print(f"Producto registrado con ID {nuevo_id}")
        if input("¿Registrar otro producto? (s/n): ").strip().lower() != "s":
            break

def consultar_productos():
    print("\n=== CONSULTAR PRODUCTOS ===")
    productos = leer_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    print("1. Buscar por ID")
    print("2. Buscar por nombre")
    print("3. Ver todos")
    opcion = input("Seleccione una opción: ").strip()
    if opcion == "1":
        try:
            id_buscar = int(input("Ingrese el ID a buscar: "))
        except ValueError:
            print("ID inválido.")
            return
        encontrados = [p for p in productos if p["id"] == id_buscar]
    elif opcion == "2":
        nombre = input("Ingrese el nombre (o parte) a buscar: ").strip().lower()
        if not nombre:
            print("Debe ingresar un nombre.")
            return
        encontrados = [p for p in productos if nombre in p["producto"].lower()]
    elif opcion == "3":
        encontrados = productos
    else:
        print("Opción inválida.")
        return
    if encontrados:
        for p in encontrados:
            mostrar_producto(p)
    else:
        print("No se encontraron coincidencias.")

def eliminar_productos():
    print("\n=== ELIMINAR PRODUCTOS ===")
    productos = leer_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    print("1. Buscar por ID")
    print("2. Buscar por nombre")
    opcion = input("Seleccione una opción: ").strip()
    if opcion == "1":
        try:
            id_buscar = int(input("Ingrese el ID a buscar: "))
        except ValueError:
            print("ID inválido.")
            return
        encontrados = [p for p in productos if p["id"] == id_buscar]
    elif opcion == "2":
        nombre = input("Ingrese el nombre (o parte) a buscar: ").strip().lower()
        if not nombre:
            print("Debe ingresar un nombre.")
            return
        encontrados = [p for p in productos if nombre in p["producto"].lower()]
    else:
        print("Opción inválida.")
        return
    if not encontrados:
        print("No se encontraron productos con ese criterio.")
        return
    print(f"\nSe encontraron {len(encontrados)} coincidencia(s):")
    for p in encontrados:
        mostrar_producto(p)
    try:
        id_eliminar = int(input("Ingrese el ID exacto del producto a eliminar (0 para cancelar): "))
    except ValueError:
        print("ID inválido. Operación cancelada.")
        return
    if id_eliminar == 0:
        print("Operación cancelada.")
        return
    producto_a_eliminar = next((p for p in encontrados if p["id"] == id_eliminar), None)
    if producto_a_eliminar is None:
        print(f"El ID {id_eliminar} no coincide con las coincidencias mostradas. No se eliminó nada.")
        return
    confirmacion = input(
        f"¿Eliminar permanentemente '{producto_a_eliminar['producto']}' (ID {id_eliminar})? (s/n): "
    ).strip().lower()
    if confirmacion != "s":
        print("Operación cancelada.")
        return
    guardar_productos([p for p in productos if p["id"] != id_eliminar])
    print(f"Producto con ID {id_eliminar} eliminado correctamente.")

def vender_productos():
    print("\n=== VENDER PRODUCTOS ===")
    productos = leer_productos()
    if not productos:
        print("No hay productos registrados.")
        return
    total_acumulado = 0.0
    ventas_realizadas = 0
    while True:
        try:
            id_buscar = int(input("Ingrese el ID del producto a vender (0 para cancelar): "))
        except ValueError:
            print("ID inválido. Venta cancelada.")
            return
        if id_buscar == 0:
            print("Venta cancelada.")
            break
        productos = leer_productos()
        producto = next((p for p in productos if p["id"] == id_buscar), None)
        if producto is None:
            print(f"No existe un producto con ID {id_buscar}.")
        elif producto["existencia"] <= 0:
            print("No hay existencias disponibles de este producto.")
        else:
            mostrar_producto(producto)
            try:
                cantidad = int(input("Cantidad a vender: "))
            except ValueError:
                print("Cantidad inválida. Venta cancelada.")
                cantidad = 0
            if cantidad <= 0:
                if cantidad != 0:
                    print("La cantidad debe ser mayor que cero.")
            elif cantidad > producto["existencia"]:
                print(f"Inventario insuficiente. Disponible: {producto['existencia']}.")
            else:
                importe = cantidad * producto["precio"]
                producto["existencia"] -= cantidad
                guardar_productos(productos)
                total_acumulado += importe
                ventas_realizadas += 1
                print(f"\nVenta realizada: {cantidad} x {producto['producto']}")
                print(f"Importe de esta venta: {importe:.2f}")
                print(f"Nueva existencia: {producto['existencia']}")
        if input("\n¿Realizar otra venta? (s/n): ").strip().lower() != "s":
            break
    print("\n=== RESUMEN DE LA SESIÓN ===")
    print(f"Ventas realizadas: {ventas_realizadas}")
    print(f"Total acumulado:   {total_acumulado:.2f}")

def main():
    if not os.path.isfile(RUTA_ARCHIVO):
        open(RUTA_ARCHIVO, "w", encoding="utf-8").close()
    while True:
        print("\n==============================")
        print("   SISTEMA DE INVENTARIO")
        print("==============================")
        print("    MENÚ PRINCIPAL")
        print("==============================")
        print("1. Registrar productos")
        print("2. Consultar productos")
        print("3. Eliminar productos")
        print("4. Vender productos")
        print("5. Salir del programa")
        opcion = input("Seleccione una opción: ").strip()
        if opcion == "1":
            registrar_productos()
        elif opcion == "2":
            consultar_productos()
        elif opcion == "3":
            eliminar_productos()
        elif opcion == "4":
            vender_productos()
        elif opcion == "5":
            print("Saliendo del sistema de inventario. Hasta pronto.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()
    
    #A5_Sistema De Inventario Completo
   #Profesor Rodrigo Inzunsa Manjarrez
   #Rodrigo Arturo Rubio Diaz
   #Cesar Ignacio Reyes Hernandez
   #Viviana Madera Gutierrez
   #Hector Oswaldo Sanchez Nava
   #Gustavo Alejandro Ibarra Vega
   #Nereyda Sanchez Valenzuela