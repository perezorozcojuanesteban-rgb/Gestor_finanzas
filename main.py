import math


movimientos = []

def menu():
    print("\nGESTOR DE FINANZAS PERSONALES\n")
    
    print("1. Registrar ingreso")
    print("2. Registrar gasto")
    print("3. Ver movimientos")
    print("4. Consultar saldo")
    print("5. Salir\n")

def registrar_movimiento(tipo):
    descripcion = input(f"Ingrese la descripción del {tipo}: ").strip()
    if descripcion == "":
        print("La descripcion no puede estar vacia, intente de nuevo.\n")
        return
    elif descripcion.isnumeric():
        print("La descripcion no puede ser un numero, intente de nuevo.\n")
        return
    try:
        valor = float(input(f"Ingrese el valor del {tipo}: "))
    except ValueError:
        print("El valor debe ser un numero.\n")
        return
    if not math.isfinite(valor):
        print("El valor debe ser un numero finito, intente de nuevo.\n")
        return
    elif valor <= 0:
        print("El valor debe ser mayor a 0, intente de nuevo.\n")
        return
    movimientos.append({"tipo": tipo, "descripcion": descripcion, "valor": valor})
    print(f"{tipo} registrado correctamente\n")

def ver_movimientos():
    if len(movimientos) == 0:
        print("No hay movimientos registrados.\n")
    else:
        for movimiento in movimientos:
            print(f"Tipo: {movimiento['tipo']}")
            print(f"Descripción: {movimiento['descripcion']}")
            print(f"Valor: ${movimiento['valor']}")
            print("\n----------------------------\n")

def consultar_saldo():
    total_ingresos = 0
    total_gastos = 0
    for movimiento in movimientos:
        if movimiento["tipo"] == "ingreso":
            total_ingresos += movimiento["valor"]
        elif movimiento["tipo"] == "gasto":
            total_gastos += movimiento["valor"]
    print(f"total de ingresos: +${total_ingresos}")
    print(f"total de gastos: -${total_gastos}")
    print(f"Saldo actual: ${total_ingresos - total_gastos}\n")

while True:
    menu()

    opcion = input("Seleccione una opción: ")


    match opcion:
        case "1":
            print("\nRegistrar ingreso\n")
            registrar_movimiento("ingreso")
        case "2":
            print("\nRegistrar gasto\n")
            registrar_movimiento("gasto")
        case "3":
            print("\nVer movimientos\n  ")
            ver_movimientos()
        case "4":
            print("\nConsultar saldo\n")
            consultar_saldo()
        case "5":
            print("\nSaliendo del gestor de finanzas personales.\n")
            break
        case _:
            print("\nOpcion no valida, intente nuevamente.\n") 