usuario_correcto = "alumno"
clave_correcta = "python123"
acceso_concedido = False
intento = 3

for cont in range (intento):
    usuario = input(f"Intento {cont + 1}/3  - Usuario: ")

    if usuario == usuario_correcto:
        clave = input("Clave: ")

        if clave == clave_correcta:
          print("Acceso concedido")
          acceso_concedido = True
          break
    else:
          print("error, credenciales invalidas")
      
    
    if cont == 2:
        print("Cuenta bloqueada")
        
    elif usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido")
        acceso_concedido = True
        break

while acceso_concedido == True:
    opcion_menu = input("1) Estado 2) Cambiar clave 3) Mensaje motivacional 4) Salir del menu." \
    " Ingrese numero de opcion: ")
    
    if opcion_menu.isdigit():
        if opcion_menu == "1":
            print("inscripto")

        elif opcion_menu == "2":
            nueva_clave = input("Ingrese nueva clave de 6 caracteres: ")
            if len(nueva_clave) == 6:
                confirmacion = input("Confirme su clave ingresada: ")
            if nueva_clave == confirmacion:
                    print("clave cambiada correctamente.")

        elif opcion_menu  == "3":
            print("Hoy es un excelente dia para estudiar programacion.")  

        elif opcion_menu == "4":
            break 
    else:
        print("error: debe ingresar un valor numerico")   


    
            

        


  




