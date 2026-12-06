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
            print("Registrar ingreso")
        case "2":
            print("Registrar gasto")
        case "3":
            print("Ver movimientos")
        case "4":
            print("Consultar saldo")
        case "5":
            print("Saliendo del gestor de finanzas personales.")
            break
        case _:
            print("Opción no válida. Por favor, intente nuevamente.")