


#Paso 1: Configuración del Personaje
while True:
    gladiador = input("----- BIENVENIDO A LA ARENA-----\nNombre del Gladiador: \n")
    if gladiador.isalpha():
        print(f"=== INICIO DEL COMBATE\n")
        break
    else:
        print("Error: Solo se permiten letras.\n")

#Paso 2: Inicialización de Estadísticas

Vida_del_Gladiador = 100 #(int)
Vida_del_Enemigo = 100 #(int)
Pociones_de_Vida  = 3 #(int)
Daño_base_AtaquePesado = 15 #(int)
Daño_base_del_enemigo = 12 #(int)
Turno_Gladiador = True #(booleano)

#Paso 3: El Ciclo de Combate

while Vida_del_Gladiador > 0 and Vida_del_Enemigo > 0:
    print(f"Vida Gladiador = {Vida_del_Gladiador}, vs Vida Enemigo = {Vida_del_Enemigo}\n")
    print("1. Ataque pesado\n2. Rafaga Veloz\n3. Curar\n")
    opcion = input("Elija una opcion: \n")
    if opcion.isdigit():
        if opcion == "1"  and Vida_del_Enemigo < 20:
            Daño_base_AtaquePesado = float(Daño_base_AtaquePesado * 1.5)
            print(f"¡Atacaste al enemigo por {Daño_base_AtaquePesado} puntos de daño!")

        elif opcion == "2":
            print("------¡Inicias una ráfaga de golpes!------\n")
            for vida_del_enemigo in range (3):
                Vida_del_Enemigo =- 5
                print("Golpe conectado por 5 de daño\n")
            print("¡El enemigo contraataca por 12 puntos!\n")
            print("====NUEVO TURNO====\n")

        elif opcion == "3":
            if Pociones_de_Vida > 0:
                Vida_del_Gladiador =+ 30
                Pociones_de_Vida =- 1
            elif Pociones_de_Vida == 0:
                print("¡No quedan pociones!")

                # ataque del enemigo
                Pociones_de_Vida = Pociones_de_Vida - daño_base_del_enemigo
                print("El enemigo te ataco por 12 puntos de daño")
    else:
        print("Error. Ingrese una opcion valida.\n")
if Vida_del_Gladiador > 0:
    print(f"VICTORIA. {gladiador} ha ganado la batalla")
if Vida_del_Gladiador <= 0:
    print("DERROTA. Has caido en combate.")
