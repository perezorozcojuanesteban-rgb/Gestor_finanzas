movimientos = []

while True:
    print("\nGESTOR DE FINANZAS PERSONALES\n")

    print("1. Registrar ingreso")
    print("2. Registrar gasto")
    print("3. Ver movimientos")
    print("4. Consultar saldo")
    print("5. Salir")
    opcion = input("Seleccione una opción: ")


    match opcion:
        case "1":
            print("\nRegistrar ingreso\n")
            descripcion = input("Ingrese la descripción del ingreso: ")
            valor = float(input("Ingrese el valor del ingreso: "))
            movimientos.append({"tipo": "ingreso", "descripcion": descripcion, "valor": valor})
            print("Ingreso registrado correctamente\n")
        case "2":
            print("\nRegistrar gasto\n")
            descripcion = input("Ingrese la descripcion del gasto:")
            valor = float(input("Ingrese el valor de el gasto: "))
            movimientos.append({"tipo": "gasto", "descripcion": descripcion, "valor": valor})
            print("Gasto registrado correctamente\n")
        case "3":
            print("\nVer movimientos\n  ")
            if len(movimientos) == 0:
                print("No hay movimientos registrados.\n")
            else:
                for movimiento in movimientos:
                    print(f"Tipo: {movimiento['tipo']}")
                    print(f"Descripción: {movimiento['descripcion']}")
                    print(f"Valor: ${movimiento['valor']}")
                    print("\n----------------------------\n")
        case "4":
            print("\nConsultar saldo\n")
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
        case "5":
            print("\nSaliendo del gestor de finanzas personales.\n")
            break
        case _:
            print("\nOpcion no valida, intente nuevamente.\n")