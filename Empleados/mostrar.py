from tabulate import tabulate
from DB.conexion import conexion, cursor

#En este archivo se encontraran todas las funciones graficas de los empleados



def tablaEmpleados(orden):

    
    columnas_validas = ["id", "edad", "departamento", "salario"]
    
    if orden not in columnas_validas:
        print("Orden invalido")
        return 
    
    sql = "SELECT * FROM empleados ORDER BY %s"
    valores = (orden,)    

    cursor.execute(sql, valores)
    
    filas = cursor.fetchall()
    
    if not filas:
        return None
    
    columnas = [col[0] for col in cursor.description]
    return (tabulate(filas, headers= columnas, tablefmt="rounded_grid"))
    



#Se usa para mostrar el registro de un empleado, se filtra por ID
def tablaEmpleado(id):
    
    sql = "SELECT * FROM empleados WHERE id = %s"
    valores = (id,)
    cursor.execute(sql, valores)
    
    fila = cursor.fetchall()
    
    if not fila:
        return None
    
      
    columnas = [col[0] for col in cursor.description]
    return(tabulate(fila, headers= columnas, tablefmt="rounded_grid"))
    
    

