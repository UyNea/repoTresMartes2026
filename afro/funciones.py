

def registrar_grupo(nombre_del_grupo, numero_de_integrantes):
    integrantes = []
    print(f"Grupo registrado: {nombre_del_grupo}")
    for i in range(numero_de_integrantes):
        integrante ={
            "nombre": input(f"Ingresa el nombre del integrante"),
            "correo": input(f"Ingresa el correo del integrante"),
            "contraseña": input("Ingresa la contraseña del integrante")
        }
        integrantes.append(integrante)
    return integrantes