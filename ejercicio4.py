energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

cerraduras_forzadas = 0
numero = ""
#se pide nombre al agente
nombre_agente = input("Ingrese su nombre: \n")
print("\n")

#mientras el nombre del agente no este vacio o no incluya caracteres que no sea texto
while nombre_agente == "" or not nombre_agente.isalpha(): 
    print("Error. Ingrese un nombre valido: ")
    nombre_agente = input("Ingrese su nombre: ")

#saludos bienvenidad juego
print(f"Hola, {nombre_agente}, que comience el escape!\n")
print("\n")

#mientras la energia sea mayor a cero, el tiempo mayor a cero y las cerraduras abiertas menor a 3, avanzamos

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    #se muestra estado y menu de opciones

    print(f" - Energia: {energia}\n - Tiempo: {tiempo}\n - Cerraduras Abiertas: {cerraduras_abiertas}\n")
    print("\n")
    print("1) Forzar Cerradura (costo: -20 energía, -2 tiempo)\n 2) Hackear panel (costo: -10 energía, -3 tiempo)\n 3) Descansar (costo: +15 energía (máx 100), -1 tiempo; si alarma ON: -10 energía extra)\n")
    
    #el agente ingresa opcion
    opcion_elegida = input("Indique opcion para la proxima jugada: ")
    print("\n")

    #indicamos que mientras la opcion elegida sean numeros, mientras las cerraduras forzadas sean menor a 3 y la alarma no se haya activado, el bucle sigue.
    if opcion_elegida.isdigit() and cerraduras_forzadas < 3 and alarma == False:
        #si la opcion elegida es 1
        if opcion_elegida == "1":
                #mostramos lo que consume por elegir esta opcion
            energia = energia - 20
            tiempo = tiempo - 2
            cerraduras_forzadas += 1
        # si la energia es menor que 40 se avisa que hay riesgo de alarma
            if energia < 40:
                print("Hay riesgo de alarma.\n")
                numero = input("ingrese un numero del 1 al 3: \n")
            #si el numero que ingreso es realmente un numero y es igual a 3 se activa la alarma y se suma 1 a la cantidad de cerraduras forzadas
                if numero.isdigit() and numero == "3":
                    alarma = True
                    print("Alarma accionada. Cerradura trabada")

            if not alarma:
                    cerraduras_abiertas = cerraduras_abiertas + 1
                    cerraduras_forzadas = 0 # Se abrió, cortamos racha
                    print(f"Cerradura abierta: {cerraduras_abiertas}")

            if cerraduras_forzadas == 3:
                    alarma = True
                    print("Alarma accionada por 3 intentos seguidos, cerradura trabada\n")
                
        elif opcion_elegida == "2":
            energia = energia - 10
            tiempo = tiempo - 3
            cerraduras_forzadas = 0
            for i in range (4):
                letra = input("Ingrese una letra: ")
                codigo_parcial += letra
                if len(codigo_parcial) >= 8:
                    cerraduras_abiertas = cerraduras_abiertas + 1
                    print("Cerradura abierta.")
        elif opcion_elegida == "3":
            cerraduras_forzadas = 0
            energia = energia + 15
            tiempo = tiempo - 1
            print(f"{energia} - {tiempo}")              

boveda_abierta = cerraduras_abiertas * 3 

print("\n--- RESULTADO ---")
if cerraduras_abiertas >= 3:
    print("¡¡VICTORIA!! Bóveda abierta.")
elif alarma and tiempo <= 3:
    print("DERROTA. Sistema bloqueado por alarma.")
else:
    print("DERROTA. Te quedaste sin recursos.")



     