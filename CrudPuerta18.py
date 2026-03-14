#DESAFÍO FINAL PHYTON + SQL- AGENDA DE TURNOS MÉDICOS (CRUD)


import sqlite3


conn = sqlite3.connect("agenda.db")
cursor= conn.cursor()


def crear_tabla(): #Este es el modo en que creé la tabla, primero
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS turnos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        dia TEXT NOT NULL,
        hora INTEGER NOT NULL,
        nombre TEXT NOT NULL,
        email TEXT NOT NULL,
        telefono INTEGER NOT NULL,
        UNIQUE(dia,hora)
    )              
    """)
    conn.commit()


crear_tabla()


def mostrar_menu(): #Este es el menú que aparecerá cada vez que el programa empiece nuevamente
    print("--------------------")
    print("BIENVENIDO AL MENÚ")
    print("--------------------")
    print(
        "\n1.Agendar nuevo turno\n"
        "2.Buscar Turno\n"
        "3.Ver todos los turnos ocupados\n"
        "4.Modificar Turno\n"
        "5.Cancelar turno\n"
        "6.Ver turnos por día\n"
        "7.Salir\n")
    print("--------------------")




def dia_input(): #Hice la función para colocar el imput aparte, por si hace falta volver a ponerlo de nuevo más adelante, y que chequee que no hay turnos los sábados y domingos
    dia= input("📅​Día de turno: ").lower()


    while dia == "sabado" or dia == "domingo":
        print ("🔸​Los días de atención son de lunes a viernes")
        dia= input("Selecciona otro día de la semana:   ").lower()
    return dia




def hora_input(): #Hice la función de colocar el imput aparte, para que cuando lo necesite en otro momento, no se olvide de validar las horas en las que se puede pedir turno (9-17)
    hora= int(input("🕒​Hora de turno (EN FORMATO 24HS):   "))


    while (hora < 9) or (hora > 17):
        print ("🔸​Los horarios de atención son entre 9 y 17")
        hora= int(input("Selecciona otra hora:   "))
    print ("-----")  
    return hora



def nombre_input(): #Esta función sólo pide nombre y lo devuelve.
    nombre= input("Nombre: ").title()
    print ("-----")  
    return nombre



def email_input(): #Pide email y valida si tiene o no arroba    
    while True:
        email= input("Email: ").lower()
        if "@" in email: #Estuve mil años para acordarme de esto!! Falté la clase en la que lo vieron y me la re compliqué jaja.
            print("Email válido")
            break
        else:
            print ("Email inválido. Inténtalo nuevamente: ")
    print ("-----")
    return email



def tlf_input(): #función que pide teléfono
    telefono= int(input("Teléfono:  "))
    print ("-----")
    return telefono




def dia_disponible(dia,hora): #Acá tomo dentro de los "()" lo que me devolvieron las funciones que nombré inputs
    cursor.execute("SELECT * FROM turnos WHERE dia=? AND  hora=?", (dia,hora)) #De esta manera sólo elige de la tabla los que coincidan en día y hora
    resultados = cursor.fetchall() #Junta los resultados


    if resultados: #¿Hay resultado?
        print("¡Turno no disponible!")
        return False
    else:
        print("¡Turno disponible!")
        return True


def borrar_tabla(): #Hice esta función para como en clase, borrar lo que venía haciendo y probar todo de cero.
    cursor.execute("DROP TABLE IF EXISTS turnos")
    conn.commit()

def mini_menu(): #mini menú para usar después en una opción
    print("--------------------")
    print("¿Cómo querés buscar?")
    print("1- Por día y hora")
    print("2- Por nombre")


def mini_menu2(): #mini menú para usar después en una opción
    print("------------")
    print("¿Qué campo querés modificar?")
    print("1. Nombre")
    print("2. Email")
    print("3. Teléfono")


def agendar_turno(): #primero tenía todo un choclo en el while true. Recién cuando terminé todo empecé a modularizarlo. Este es la primera opción que elige el usuario.
    dia=dia_input()
    hora=hora_input()
    if dia_disponible(dia,hora): #Se fija si ese día hay o no un turno agendado, con la función que está más arriba.
        nombre=nombre_input() #pide uno por uno los datos que va a guardar.
        email=email_input()
        telefono=tlf_input()
        cursor.execute(
        "INSERT INTO turnos (dia,hora,nombre,email,telefono) VALUES (?, ?, ?, ?, ?)",
        (dia, hora, nombre, email, telefono) #Los agrega a la tabla
    )
        conn.commit()
        print("Turno agendado con éxito.")
    else:
        print("No se pudo agendar el turno.")


def buscar_turno():
    while True:
        mini_menu()
        try:
            opcion2= int(input("¿Qué opción eliges?"))
        except ValueError:
            print("❌ ​OPCIÓN NO VÁLIDA ❌​")
            continue

        if opcion2==1: #Esta opción en el menú era "Buscar por día y hora"
            diaBuscar= input("Ingresá el día:  ").lower()
            horaBuscar= int(input("Ingresá la hora: (Formato 24hs. Recuerda que los turnos son de 9 a 17hs)"))

            cursor.execute("SELECT * FROM turnos WHERE dia = ? AND hora = ?", (diaBuscar, horaBuscar))
            resultado = cursor.fetchall()
        
            if resultado:
                print(f"Turnos encontrados para {nombreBuscar}:")
                for turno in resultado:
                    print(f"{turno[1]} - {turno[2]} hs")

                break
            else:
                print("❌ No hay turno agendado para ese momento.")
            break


        else: #Esta opción el menú era "buscar por nombre"
            nombreBuscar= input("Ingresá el nombre:  ").title()
            cursor.execute("SELECT * FROM turnos WHERE nombre = ?" , (nombreBuscar,))
            resultado = cursor.fetchone()

            if resultado:
                for nombreAgendado in resultado:
                    print(f"Turnos encontrados para {nombreBuscar} ")
                    print(nombreAgendado)
                    break
            else:
                print("No se encontraron turnos con ese nombre exacto.")
        break


def ver_turnos_ocupados():
    diasSemana= ["lunes", "martes", "miércoles","jueves", "viernes"] #Una lista con todos los nombres de la semana, que va a usar para recorrer después y ver si hay una igualdad.

    for diaLista in diasSemana:
        cursor.execute("SELECT * FROM turnos WHERE dia = ? ORDER BY hora", (diaLista,))
        resultado= cursor.fetchall()
        if resultado:
            for turnoEseDia in resultado:
                print(f"{turnoEseDia[1]} - {turnoEseDia[2]} hs | {turnoEseDia[3]}")
        else:
            print("No hay turnos registrados")



def modificar_turno():
    diaCambiar= input("¿Qué día es el turno que quieres modificar?").lower() #pide día y hora para ver a qué turno se refiere
    horaCambiar= int(input("¿A qué hora es el turno que quieres modificar?"))


    cursor.execute("SELECT * FROM turnos WHERE dia = ? AND hora = ?", (diaCambiar,horaCambiar))
    resultado = cursor.fetchone()


    if resultado: #Si encuentra ese turno...
        print(f"El turno es: {resultado}")


        while True:
            mini_menu2()
            try:
                opcion3= int(input("¿Qué opción eliges?"))
            except ValueError:
                print("❌ ​OPCIÓN NO VÁLIDA ❌​")
            if opcion3==1: #Acá, en cada opción, le pide al usuario el nuevo"X" y reemplaza el anterior.
                nuevoNombre = nombre_input()
                cursor.execute("UPDATE turnos SET nombre=? WHERE dia=? AND hora= ?", (nuevoNombre,diaCambiar,horaCambiar))

            elif opcion3==2:
                nuevoEmail = email_input()
                cursor.execute("UPDATE turnos SET email = ? WHERE dia=? AND hora= ? ", (nuevoEmail,diaCambiar,horaCambiar))

            elif opcion3==3:
                nuevoTelefono = tlf_input()
                cursor.execute("UPDATE turnos SET telefono = ? WHERE dia=? AND hora= ?", (nuevoTelefono,diaCambiar,horaCambiar))
            
            elif opcion3 == 4:
                break
            else:
                print("opción no válida")
            

    else:
        print("❌ No se encontraron turnos con ese día y hora.")      
    
    conn.commit()
    print("✅ Turno actualizado con éxito.")

def cancelar_turno():
    diaCancelar= input("¿Qué día es el turno que quieres cancelar?").lower()#De nuevo, pide día y hora para encontrar el turno específico al que se refiere el usuario.
    horaCancelar= int(input("¿A qué hora es el turno que quieres modificar?"))


    cursor.execute("SELECT * FROM turnos WHERE dia = ? AND hora = ?", (diaCancelar,horaCancelar))
    resultado = cursor.fetchone()


    if resultado: #Si encuentra ese turno...
        print(f"El turno es: {resultado}") #Lo va a mostrar.


        while True:
            try:
                opcion3= input("¿Estás seguro que quieres cancelarlo?").lower()
            except ValueError:
                print("❌ ​OPCIÓN NO VÁLIDA ❌​")

            if opcion3=="si" or opcion3=="sí":
                cursor.execute("DELETE FROM turnos WHERE dia = ? AND hora = ?",(diaCancelar,horaCancelar))
                conn.commit()
                print("✅ Turno cancelado con éxito.")

            elif opcion3=="no":
                print("El turno no será borrado.")


            else:
                print("❌ ​RESPUESTA NO VÁLIDA ❌​")


            break




def ver_turno_dia(): #Los muestra todos según el día que le pidas
    verDia= input("¿De qué día de la semana quieres ver los turnos?").lower()
    cursor.execute("SELECT * FROM turnos WHERE dia = ?", (verDia,))
    resultado = cursor.fetchall()
    if resultado:
        for turnoEseDia in resultado:
            print(f"Día: {turnoEseDia[1]} | Hora: {turnoEseDia[2]} | Nombre: {turnoEseDia[3]}")

    else:
        print("No hay turnos registrados ese día")
    print("------------")




####Acá empieza el while true donde todo sucede.


while True:
    mostrar_menu()
    try:
        opcion = int(input("¿Qué opción eliges?"))
    except ValueError:
        print("❌ ​OPCIÓN NO VÁLIDA ❌​")
        continue


    if opcion==1:
        agendar_turno()

    elif opcion==2:
        buscar_turno()

    elif opcion==3:
        ver_turnos_ocupados()


    elif opcion==4:
        modificar_turno()


    elif opcion==5:
        cancelar_turno()


    elif opcion==6:
        ver_turno_dia()

    elif opcion==7:
        break


    else:
        print("¡Opción no disponible!")