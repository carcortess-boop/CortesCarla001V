def mostrar_menu ():
    print("===================MENU======================")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=============================================")

def leer_opcion():
    opcion_valida = False
    
    while opcion_valida == False:
        try:
            opcion = int(input("Ingrese la opción que desea seleccionar: "))
            
            if opcion < 1 or opcion > 6:
                print("Debe seleccionar una opción válida")
            else:
                opcion_valida = True
        except ValueError:
            print("Error: debe ingresar un número entero válido")
    
    return opcion

def leer_entero(mensaje):
    numero_valido = False
    
    while numero_valido == False:
        try:
            numero = int(input(mensaje))
            numero_valido = True
        except ValueError:
            print("Error: debe ingresar un número entero válido")
    
    return numero

def validar_texto_no_vacio(texto):
    return texto.strip() != ""

def validar_si_no(respuesta):
    respuesta = respuesta.lower()
    return respuesta == "s" or respuesta == "n"

def validar_entero_mayor_0(numero):
    return numero > 0

def validar_entero_mayor_igual_0(numero):
    return numero >= 0

def buscar_codigo(diccionario, codigo):
    encontrado = False
    
    for clave in diccionario:
        if clave.upper() == codigo.upper():
            encontrado = True
    
    return encontrado

def unidades_categoria(categoria, prendas, bodega):
    unidades_totales = 0
    
    for codigo in prendas:
        if prendas[codigo][1].lower() == categoria.lower():
            unidades_totales += bodega[codigo][1]
    
    print(f"Total para la categoría {categoria}: {unidades_totales}")

def busqueda_precio(prendas, bodega, minimo, maximo):
    lista_prendas = []
    
    for codigo in prendas:
        precio = bodega[codigo][0]
        unidades = bodega[codigo][1]
        
        if precio >= minimo and precio <= maximo and unidades != 0:
            lista_prendas.append(f"{prendas[codigo][0]}--{codigo}")
    
    lista_prendas.sort()
    
    if len(lista_prendas) == 0:
        print("No hay prendas en ese rango de precios")
    else:
        print("Las prendas encontradas son:", lista_prendas)


def actualizar_precio(prendas, bodega, codigo, nuevo_precio):
    actualizado = False
    
    if buscar_codigo(prendas, codigo) == True:
        for clave in bodega:
            if clave.upper() == codigo.upper():
                bodega[clave][0] = nuevo_precio
                actualizado = True
    
    return actualizado

def validar_codigo(codigo):
    return validar_texto_no_vacio(codigo)

def validar_nombre(nombre):
    return validar_texto_no_vacio(nombre)

def validar_categoria(categoria):
    return validar_texto_no_vacio(categoria)

def validar_talla(talla):
    return validar_texto_no_vacio(talla)

def validar_color(color):
    return validar_texto_no_vacio(color)

def validar_material(material):
    return validar_texto_no_vacio(material)

def validar_es_unisex(es_unisex):
    return validar_si_no(es_unisex)

def validar_precio(precio):
    return validar_entero_mayor_0(precio)

def validar_unidades(unidades):
    return validar_entero_mayor_igual_0(unidades)

def agregar_prenda(codigo, nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega):
    codigo = codigo.strip().upper()
    
    if buscar_codigo(prendas, codigo) == True:
        return False
    
    prendas[codigo] = [nombre, categoria, talla, color, material, es_unisex]
    bodega[codigo] = [precio, unidades]
    
    return True

def eliminar_prenda(codigo, prendas, bodega):
    codigo = codigo.strip().upper()
    
    if buscar_codigo(prendas, codigo) == False:
        return False
    
    del prendas[codigo]
    del bodega[codigo]
    
    return True

def main():
    prendas = {
        'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
        'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
        'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
        'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
        'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
        'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False]

    }
    bodega = {
        'S001': [7990, 12],
        'S002': [19990, 0],
        'S003': [29990, 3],
        'S004': [24990, 6],
        'S005': [17990, 8],
        'S006': [14990, 2]
    }
    
    opcion = 0
    
    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()
        
        match opcion:
            case 1:
                categoria = input("Ingrese la categoría que desea consultar: ").strip()
                unidades_categoria(categoria, prendas, bodega)
            case 2:
                minimo = leer_entero("Ingrese el valor mínimo para buscar prenda: ")
                maximo = leer_entero("Ingrese valor máximo para buscar prendas: ")
                
                while minimo < 0 or maximo < 0 or minimo > maximo:
                    print("Error: los valores deben ser mayor o igual a 0 y el valor mínimo ingresado no puede ser mayor al valor máximo")
                    minimo = leer_entero("Ingrese el valor mínimo para buscar prenda: ")
                    maximo = leer_entero("Ingrese valor máximo para buscar prendas: ")
                    
                busqueda_precio(prendas, bodega, minimo, maximo)
            case 3:
                respuesta = "s"
                
                while respuesta == "s":
                    
                    codigo = input("Ingrese el código de la prenda: ").strip().upper()
                    nuevo_precio = leer_entero("Ingrese el nuevo precio de la prenda: ")
                
                    while validar_entero_mayor_0(nuevo_precio) == False:
                        print("Error: el valor ingresado debe ser un entero mayor a 0")
                        nuevo_precio = leer_entero("Ingrese el nuevo precio de la prenda: ")
                    
                    resultado = actualizar_precio(prendas, bodega, codigo, nuevo_precio)
                    
                    if resultado == True:
                        print("Precio actualizado")
                    else:
                        print("El código no existe")
                    
                    respuesta = input("¿Desea actualizar otro precio? (s/n): ").strip().lower()
                    
                    while validar_si_no(respuesta) == False:
                        print("Solo se puede ingresar s o n")
                        respuesta = input("¿Desea actualizar otro precio? (s/n): ").strip().lower()
            case 4:
                codigo = input("Ingrese el código de la prenda: ").strip().upper()
                nombre = input("Ingrese el nombre de la prenda: ").strip()
                categoria = input("Ingrese la categoría de la prenda: ").strip()
                talla = input("Ingrese la talla de la prenda: ").strip()
                color = input("Ingrese el color de la prenda: ").strip()
                material = input("Ingrese el material de la prenda: ").strip()
                unisex = input("¿La prenda es unisex? (s/n): ").strip().lower()
                precio = leer_entero("Ingrese el precio de la prenda: ")
                unidades = leer_entero("Ingrese las unidades de la prenda: ")
                
                if validar_codigo(codigo) == False:
                    print("El código ingresado esta vacío")
                
                elif validar_nombre(nombre) == False:
                    print("El dato ingresado no puede estar vacío")
                
                elif validar_categoria(categoria) == False:
                    print("El dato ingresado no puede estar vacío")
                
                elif validar_talla(talla) == False:
                    print("El dato ingresado no puede estar vacío")
                    
                elif validar_color(color) == False:
                    print("El dato ingresado no puede estar vacío")
                
                elif validar_material(material) == False:
                    print("El dato ingresado no puede estar vacío")
                
                elif validar_es_unisex(unisex) == False:
                    print("Solo puede ingresar s o n")
                
                elif validar_precio(precio) == False:
                    print("El precio debe ser mayor que 0")
                
                elif validar_unidades(unidades) == False:
                    print("Las unidades deben ser mayor o igual a 0")
                
                else:
                    if unisex == "s":
                        es_unisex = True
                    else:
                        es_unisex = False
                    
                    resultado = agregar_prenda(codigo,nombre, categoria, talla, color, material, es_unisex, precio, unidades, prendas, bodega)
                    
                    if resultado == True:
                        print("Prenda agregada")
                    else:
                        print("El código ya existe")
            case 5:
                codigo = input("Ingrese el código de la prenda que desea eliminar: ").strip().upper()
                
                resultado = eliminar_prenda(codigo, prendas, bodega)
                
                if resultado == True:
                    print("Prenda eliminada")
                else:
                    print("El código no existe")
            case 6:
                print("Programa finalizado")
            case _:
                print("Opción inválida")

main()