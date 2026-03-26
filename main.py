import os

from DB.conexion import conexion, cursor
from Empleados import crear, mostrar, actualizar, borrar



opcion_principal = None #opciones de menu principal
opcion_crear: None #opciones del submenu 1: crear
opcion_ver: None#opciones del submenu 2: ver
opcion_actualizar: None#opciones del submenu 3: actualizar
opcion_borrar: None#opciones del menu 4: borrar

id_empleado = None
nombre_empleado = None
edad_empleado = None
departamento_empleado = None
salario_empleado = None

#Esta funcion comprueba si un empleado existe en la base de datos segun su ID

#retornando false o true 
def esEmpleado(id):
    
    sql = 'SELECT id FROM empleados WHERE id = %s'
    
    valores = (id,)

    cursor.execute(sql, valores)
    
    return bool(cursor.fetchone())





#Esta funcion es un conversor numerico,por defecto convierte a entero
#retorna dos valores, el primero que corresponder a la conversion ya realizada y el segundo que corresponde al error (si no hay error retorna None)
def convertir_numero(valor, tipo=int):
    
    try:
        return tipo(valor), None
    except ValueError:
        
        return None, True



        
    
    
#funcion para limpiar la interfaz, usara un comando u otro dependiendo del sistema operativo
def limpiarInterfaz():
 return os.system('cls' if os.name == 'nt' else 'clear')#eto lo tuve que saca de chatgpt poque uso linux



#Interfaz
while True:
 
 try:
     
  limpiarInterfaz()
  while True:
    #Opciones del menu principal
     print(">>Administrador de empleados<< \n")

     print("1. Crear nuevo empleado. \n") 
                
     print("2. Ver empleados \n")

     print("3. Actualizar empleado. \n")

     print("4. Borrar empleado")

    
     opcion_principal, error = convertir_numero(input(">> ")) #recibe la opcion y la convierte a entero
     
     #evaluamos lo sigte
     
     if error: #Si la conversion da error
         
         limpiarInterfaz()
         print("--No se permiten letras, caracteres o decimales en este campo") 
         continue
         
         
     if opcion_principal < 1 or opcion_principal > 4:# si la opcion ingresada esta fuera de rango
         
        limpiarInterfaz()
        print("\nOpcion invalida (1-4)")
        

     break #Continuar con el programa
  
 except Exception as e:
    print("Error, la interfaz principal fallo: {}".format(e))
    
    




 match opcion_principal:

  #Menu 1: crear empleado
  case 1:
   try:

     limpiarInterfaz()
     while True:
        
        #Nombre del empleado
        print("<Presione <<ENTER>> para salir>")
        nombre_empleado = input("\nNombre del empleado: ")

        #Retroceder de menu si se preciona enter
        if not nombre_empleado:
            break
        
        #Edad del empleado
        while True:
            edad_empleado, error = convertir_numero(input("Edad del empleado: "))
         
            if error:
              print("-- No se permiten letras, caracteres ni decimales en este campo.")
              continue
            
            break
       
        #Departamento del empleado
        departamento_empleado = input("Departamento del empleado: ")

        while True:
            
            salario_empleado, error = convertir_numero(input("Salario: "), float)
                
            if error:
            
              print("No se permiten letras ni caracteres en este campo.")
              continue
          
            break
        
        
        #creamos el empleado y damos mensaje de confirmacion
        crear.empleado(nombre_empleado, edad_empleado, departamento_empleado, salario_empleado)
        print("<<Empleado añadido con exito>>")
        
        input()
        
        break
        


   except Exception as e:
    print("Error en la interfaz de crear empleado: {}".format(e))









##Opciones de menu2: 2.1 Mostrar empleado por id, 2.2 mostrar todos los empleados
  case 2:
      
    try:
    
      limpiarInterfaz()
      
      while True:
        
        print("<Presione <<ENTER>> para retroceder>")
        print("1. Buscar empleado por id")
        print("2. Ver todos los empleados")
        
       
        opcion_ver, error = convertir_numero(input(">> "), int) #Recibir eleccion de opciones y filtrar segun lo siguiente:
        
        
        if not opcion_ver:#Si se presiona enter volver a mostrar menu principal
          break
      
        if error: #Si hubo algun error de conversion (osea que no es un entero), se volvera a mostrar el menu 2.1
        
           limpiarInterfaz()
           print("--No se permiten letras, caracteres ni decimales.")
           continue
       
       
        if opcion_ver < 1 or opcion_ver > 2: #Si la opcion ingresada no esta en el rango de opciones se vuelve a mostrar el menu 2.1
                limpiarInterfaz()
                print("--Opcion fuera de rango (1-2)")
                
                
        #opciones del menu 2
        match opcion_ver:
        
         case 1:#submenu 2.1: mostrar empleado por id
             
          limpiarInterfaz()#limpiar interfaz
          
          while True:
                
              
              print("<Presiona <<ENTER>> para salir>")
              print("Ingresar id")
            
            
             #Filtros
              id_empleado, error = convertir_numero(input(">> "))
            
              if not id_empleado:  #si el usuario presiona enter
                   limpiarInterfaz()
                   break
            
              if error: #si el usuario ingresa un valor no entero
            
                   limpiarInterfaz()
                   print("--El id no puede contener letras, caracteres o decimales.")
                   continue
               
              if not esEmpleado(id_empleado): #si el id no existe
                  
                   limpiarInterfaz()
                   print("--Empleado no registrado")
                   continue
            
              limpiarInterfaz()
              empleado = mostrar.tablaEmpleado(id_empleado)#Tabla del empleado
            
  
              
 
            
              print(empleado) #Dibujar la tabla
                                
    
        #Submenu 2.2: Mostrar tabla con todos los empleados
         case 2:
            
            limpiarInterfaz()
            empleados = mostrar.tablaEmpleados("id") #Declaramos la tabla
            
            #Aplicamos un filtro por si la tabla esta vacia
            if not empleados:
                 limpiarInterfaz()
                 print("--No hay ningun empleado")
                    

            print(empleados)#Se dibuja la tabla en pantalla
                                
            input("\n< Presiona <<ENTER>> para salir >")
            break
                    

     
    except Exception as e:
        raise print("Error en el menu 2: {}".format(e))    
            
     





    
    
#Menu 3. ACTUALIZAR EmPLEADOS
  case 3:
    try:
     
       limpiarInterfaz()#borrar todo en pantalla

       while True:
          print("<Presione <<ENTER>> para retroceder>")
          print("Ingresar ID del empleado")
          
          
          id_empleado, error = convertir_numero(input(">> "))
          
          #Evalua los sigtes filtros:
          if not id_empleado:#si no se ingresa nada, osea se preciona ENTER 
              
              limpiarInterfaz()
              print("--Empleado no encontrado")
              break
          
          if not esEmpleado(id_empleado): #Si la tabla esta vacia/si el empleado no existe
              
            limpiarInterfaz()
            print("--Empledo no registrado")
            continue
              
         
          if error: #Si da error en la conversion
              
              limpiarInterfaz()
              print("--No se permiten letras, caracteres ni decimales")
              continue
          

          limpiarInterfaz()
          #empleado = mostrar.tablaEmpleado(id_empleado) # se declara la tabla correspondiente al empleado
          
 
          #Submenu 3.1 actualizar: 
          # submenu 3.1.1 actualizar nombre.
          # submenu 3.1.2 actualizar edad
          # submenu 3.1.3 atualizar departamento, 
          # submenu 3.1.4 actualizar salario              
          while True:
             empleado = mostrar.tablaEmpleado(id_empleado)#re asigna la tabla
             print(empleado)
             print("<Presione <<ENTER>> para retroceder>")
             
             #Mostrar submenues
             print("1. Actualizar nombre") 
             print("2. Actualizar edad")
             print("3. Actualizar departamento")
             print("4. Actualizar salario")


            #Aplicar los sigtes filtros
             opcion_actualizar, error = convertir_numero(input(">> "))

             if opcion_actualizar < 1 or opcion_actualizar > 4:
                 limpiarInterfaz()
                 print("--Opcion desconocida")
                 continue
                 

             if not opcion_actualizar:#Si se presiona ENTER
                 limpiarInterfaz()
                 continue #volver al menu anterior 

             if error: #Si da error en la conversion
                 
                    limpiarInterfaz()
                    print("--No se permiten letras, caracteres o decimales.")
                    continue #Volver a escribir las opciones del submenu
          
     
             limpiarInterfaz()#limpiar la interfaz

             #Submenues
             match opcion_actualizar:
                 
               #submenu 3.1.1:
               #modificar nombre
               case 1:
        
                   print(empleado)#dibuja la tabla correspondiente al id ingresado
                   
                   nombre_empleado = input("Nuevo nombre: ")#solicitar el nuevo nombre
                   
                   actualizar.nombre(nombre_empleado, id_empleado)#llama la funcion de actualizar la edad
                 
                   limpiarInterfaz()
                   print("<<Nombre actualizado>>")
                   
                   
            
            #ubmenu 3.1.2
            #modificar nombre
               case 2:
                   
                   print(empleado)#dibuja la tabla correspondiente
                 
                   edad_empleado, error = convertir_numero(input("Edad a insertar: "))#Pedir al usuario la nueva edad
                 
                 
                   if error: #si la conversion tuvo algun fallo
                       
                       limpiarInterfaz()
                       print("--No se permiten letras, caracteres o decimales")
                       continue
                 
                   actualizar.edad(edad_empleado, id_empleado)#actualizar edad
                   limpiarInterfaz()
                   print("<<Edad actualizada>>")
                 
                 
            #Submenu 3.1.3
            #modificar departamento
               case 3:
                   
                 
                   print(empleado)#dibuja tabla
                 
                   departamento_empleado = input("Departamento a insertar: ") #pedir departamento
                 
                   actualizar.departamento(departamento_empleado, id_empleado)#actualizar campo departamento
                 
                   limpiarInterfaz()
                   print("<<Departamento actualizado>>") 
                   
                 
            #Submenu 3.1.4 
            #modifificar salario
               case 4:
                   
                   print(empleado)#dibujar tabla correspondiente 
     
                   salario_empleado, error = convertir_numero(input("Salario a insertar: ")) #solicitar salario
                 
                 
                   if error:#verificar conversion
                     
                       limpiarInterfaz()
                       print("--No se permiten letras, caracteres o decimales")
                       continue
                 
                   actualizar.salario(salario_empleado, id_empleado)#actualizar salario
                 
                   limpiarInterfaz()
                   print("<<Salario actualizado>>")


#Volver al menu principal

    except Exception as e:
      print("Error en el submenu 3: {}".format(e))
 
 
 
 
 
 
 #Menu Borrar
 
  case 4:
      
    try: 
        
       limpiarInterfaz()
       while True:
           
          print("<Presione <<ENTER>> para salir> \n")
          print("Ingresa el ID del empleadoa borrar")
           
          #Solicitar id del empleado y filtrar segun las sigtes condiciones:
          id_empleado, error = convertir_numero(input(">> "), int)
          
           
          if not id_empleado: #Si se preciona enter
               limpiarInterfaz()
               break #vuelve al menu Anterior
               
               
         
          if not esEmpleado(id_empleado): #si no existe el empleado
             
               limpiarInterfaz()
               print("--Empleado no registrado")
               continue #repetir bucle 
         
          if error:  #Si la conversion otorga algun error
               limpiarInterfaz()
               print("--No se permiten letras, caracteres o decimales.")
               continue
           
    
          borrar.borrar(id_empleado)
          limpiarInterfaz()
          print("<<Empleado borrado con exito>>")
          
        
        
        
            

    except Exception as e:
       print("Error en el menu 4: {}".format(e))
    
    

 

    

        
        
    
    

    
    
    
        
    


