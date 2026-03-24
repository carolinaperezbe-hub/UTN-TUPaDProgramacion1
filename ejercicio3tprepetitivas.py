lunes1 = ""; lunes2 = ""; lunes3 = ""; lunes4 = ""
martes1 = ""; martes2 = ""; martes3 = ""
opcion = "1,2,3,4"

nombre_operador = input("Nombre operador: ")

while True:
    opcion = input("1. Reservar turno\n 2. Cancelar turno (por nombre)\n 3. Ver agenda del día\n 4. Ver resumen general\n 5. Cerrar sistema\n Ingrese opcion:")
    "\n"
    if opcion.isdigit():
        if opcion == "1":
                dia_turno = input("1. Lunes \n 2. Martes\n Elegir dia:\n ")
                nombre_paciente = input("Ingrese su nombre: ")
                if nombre_paciente.isalpha():
                    if dia_turno == "1":
                          if nombre_paciente == lunes1 or nombre_paciente == lunes2 or nombre_paciente == lunes3 or nombre_paciente == lunes4:
                            print("ya tiene turno ese dia!\n")
                            "//////////////////////"
                          elif lunes1 == "":
                               lunes1 = nombre_paciente
                               print("turno agendado.\n")
                          elif lunes2 == "":
                               lunes2 = nombre_paciente
                               print("turno agendado.\n")
                          elif lunes3 == "":
                               lunes3 = nombre_paciente
                               print("turno agendado.\n")
                          elif lunes4 == "":
                               lunes4 = nombre_paciente
                               print("turno agendado.\n")
                              
                          else:
                              print("no hay mas cupos para ese dia.\n")
                    elif dia_turno == "2":
                        if nombre_paciente == martes1 or nombre_paciente == martes2 or nombre_paciente == martes3: 
                            print("ya tiene turno ese dia!")
                        elif martes1 == "":
                              print("turno agendado.")
                        elif martes2 == "":
                              print("turno agendado.")
                        elif martes3 == "":
                              print("turno agendado.")
                        else:
                              print("no hay mas cupos para ese dia.")
        if opcion == "2":
                dia_turno = input("Elegir dia:\n 1. Lunes\n 2. Martes") 
                nombre_paciente = input("Ingrese su nombre: ")
                if nombre_paciente.isalpha():
                    if dia_turno == "1":
                        if nombre_paciente == lunes1:
                             lunes1 = ""
                             print("turno cancelado")
                        if nombre_paciente == lunes2:
                             lunes2 = ""
                             print("turno cancelado")
                        if nombre_paciente == lunes3:
                             lunes3 = ""
                             print("turno cancelado")
                        if nombre_paciente == lunes4:
                             lunes4 = ""
                             print("turno cancelado")
                        else:
                            print("No se encontró al paciente ese día.")
        if opcion == "3":
             consulta_dia = input("Desea ver la agenda del dia lunes (1) o del dia martes (2)? Indique el numero deseado: ")
             if consulta_dia == "1":
                    print(f"turno 1 {lunes1 if lunes1 != "" else "(libre)"}")
                    print(f"turno 1 {lunes2 if lunes2 != "" else "(libre)"}")
                    print(f"turno 1 {lunes3 if lunes3 != "" else "(libre)"}")
                    print(f"turno 1 {lunes4 if lunes4 != "" else "(libre)"}")
             if consulta_dia == "2":
                    print(f"turno 1 {martes1 if martes1 != "" else "(libre)"}")
                    print(f"turno 1 {martes2 if martes2 != "" else "(libre)"}")
                    print(f"turno 1 {martes3 if martes3 != "" else "(libre)"}")
        elif opcion == "4":
             cant_lunes = (lunes1 != "") + (lunes2 != "") + (lunes3 != "") + (lunes4 != "")         
             cant_martes = (martes1 != "") + (martes2 != "") + (martes3 != "")

             print(f"Lunes: {cant_lunes} ocupados, {4 - cant_lunes} disponibles")
             print(f"Martes: {cant_martes} ocupados, {3 - cant_martes}")

             if cant_lunes > cant_martes:
                  print("Dia con mas turnos: lunes.")
             if cant_martes > cant_lunes:
                  print("dia con mas turnos: martes.") 
        else:
             break


        
                


   


